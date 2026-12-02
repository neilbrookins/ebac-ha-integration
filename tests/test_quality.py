"""What Home Assistant's integration quality scale asks of EBaC (Silver and
Gold): changing its address (reconfigure), its device, its diagnostics,
its translated name, icon and errors, and logging once when EBaC stops
answering and once when it answers again."""

from __future__ import annotations

import json
import logging
from pathlib import Path

import pytest
from freezegun.api import FrozenDateTimeFactory

from homeassistant.config_entries import SOURCE_RECONFIGURE, ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers import entity_registry as er
from pytest_homeassistant.common import MockConfigEntry

from custom_components.ebac.const import CONF_URL, DOMAIN
from custom_components.ebac.diagnostics import async_get_config_entry_diagnostics
from custom_components.ebac.tts import ENTITY_ID

from .fake_ebac import URL, FakeEbac
from .test_init import check_now

COMPONENT = Path(__file__).parent.parent / "custom_components" / DOMAIN


# ---- changing EBaC's address (reconfigure)


async def reconfigure(hass: HomeAssistant, entry: MockConfigEntry):
    return await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_RECONFIGURE, "entry_id": entry.entry_id}
    )


async def test_reconfigure(hass: HomeAssistant, ebac: FakeEbac, entry: MockConfigEntry) -> None:
    result = await reconfigure(hass, entry)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "reconfigure"

    # (the same fake EBaC, by another name for its address, typed with a
    # "/" at the end)
    moved = URL.replace("/cgi-bin/ebac", "/cgi-bin/ebac/")
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_URL: f" {moved} "}
    )
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "reconfigure_successful"
    await hass.async_block_till_done()
    assert entry.data[CONF_URL] == URL
    # the options kept, and EBaC set up again
    assert entry.options["translation"] == "AV"
    assert entry.state is ConfigEntryState.LOADED


async def test_reconfigure_cannot_connect(
    hass: HomeAssistant, ebac: FakeEbac, entry: MockConfigEntry
) -> None:
    result = await reconfigure(hass, entry)
    ebac.down = True
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_URL: "http://ebac.test:8080/cgi-bin/nowhere"}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "cannot_connect"}
    # the address as it was
    assert entry.data[CONF_URL] == URL

    ebac.down = False
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_URL: URL})
    assert result["reason"] == "reconfigure_successful"
    await hass.async_block_till_done()  # (EBaC set up again)
    assert entry.state is ConfigEntryState.LOADED


# ---- the device, and EBaC voice's name and icon


async def test_device(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    devices = dr.async_entries_for_config_entry(dr.async_get(hass), entry.entry_id)
    assert len(devices) == 1
    device = devices[0]
    assert (DOMAIN, entry.entry_id) in device.identifiers
    assert device.name == "EBaC"
    assert device.entry_type is dr.DeviceEntryType.SERVICE
    assert device.sw_version == "1.3.0"  # (the fake EBaC's release)

    voice = er.async_get(hass).async_get(ENTITY_ID)
    assert voice is not None
    assert voice.device_id == device.id
    assert voice.has_entity_name
    assert voice.translation_key == "voice"
    # its name, the device's and its own: as before
    assert hass.states.get(ENTITY_ID).attributes["friendly_name"] == "EBaC voice"


def test_translations_match() -> None:
    """strings.json, and its English, translations/en.json, the same; and
    each translation key the code uses is in it."""
    strings = json.loads((COMPONENT / "strings.json").read_text(encoding="utf-8"))
    english = json.loads((COMPONENT / "translations" / "en.json").read_text(encoding="utf-8"))
    assert strings == english
    assert strings["entity"]["tts"]["voice"]["name"]
    for key in ("not_ready", "no_voice"):
        assert strings["exceptions"][key]["message"]
    assert "reconfigure" in strings["config"]["step"]
    icons = json.loads((COMPONENT / "icons.json").read_text(encoding="utf-8"))
    assert icons["entity"]["tts"]["voice"]["default"].startswith("mdi:")


# ---- diagnostics


async def test_diagnostics(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    diagnostics = await async_get_config_entry_diagnostics(hass, entry)
    assert diagnostics["url"] == URL
    assert diagnostics["options"]["translation"] == "AV"
    assert diagnostics["ebac"]["release"] == "1.3.0"
    assert {t["name"] for t in diagnostics["translations"]} >= {"AV"}
    assert diagnostics["reading"]["translation"] == "AV"
    assert diagnostics["reading"]["books"] > 0
    assert diagnostics["assist_may"]["change"] is False
    # (where someone was reading is theirs: only how many places)
    assert isinstance(diagnostics["places_kept"], int)
    json.dumps(diagnostics)  # (downloadable as it is)


async def test_diagnostics_while_unreachable(
    hass: HomeAssistant, ebac: FakeEbac, entry: MockConfigEntry
) -> None:
    ebac.down = True
    diagnostics = await async_get_config_entry_diagnostics(hass, entry)
    assert diagnostics["ebac"].startswith("(no answer")
    assert diagnostics["reading"]["translation"] == "AV"


# ---- logged once when EBaC stops answering, and once when it answers again


async def test_logged_once_each_way(
    hass: HomeAssistant,
    ebac: FakeEbac,
    entry: MockConfigEntry,
    freezer: FrozenDateTimeFactory,
    caplog: pytest.LogCaptureFixture,
) -> None:
    caplog.set_level(logging.INFO, logger="custom_components.ebac")
    ebac.down = True
    await check_now(hass, freezer, 30)  # (six checks)
    stopped = [r for r in caplog.records if "can't be reached" in r.getMessage()]
    assert len(stopped) == 1
    assert stopped[0].levelno == logging.WARNING

    ebac.down = False
    await check_now(hass, freezer, 15)  # (three checks)
    back = [r for r in caplog.records if "answers again" in r.getMessage()]
    assert len(back) == 1


async def test_voice_stays_available_while_unreachable(
    hass: HomeAssistant, ebac: FakeEbac, entry: MockConfigEntry, freezer: FrozenDateTimeFactory
) -> None:
    """EBaC voice needs only the voice it speaks with: while EBaC can't be
    reached, it is as available as before (unavailable here, as there is
    no other voice in these tests), not made so by EBaC."""
    before = hass.states.get(ENTITY_ID).state
    ebac.down = True
    await check_now(hass, freezer, 10)
    assert hass.states.get(ENTITY_ID).state == before
