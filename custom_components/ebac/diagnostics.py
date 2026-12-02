"""EBaC's diagnostics (Settings > Devices & services > EBaC > Download
diagnostics): what a bug report needs, from EBaC as it is set up now.

The places each voice device last heard are left out, but how many: where
someone was reading is theirs. Nothing else here is private: the address
is the EBaC app's on the home network, and the options are EBaC's own.
"""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

from . import EbacConfigEntry
from .api import EbacError
from .const import CONF_URL
from .tts import speak_with


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: EbacConfigEntry
) -> dict[str, Any]:
    """EBaC as set up, and what it answers now."""
    data = entry.runtime_data
    try:
        translations: list[dict[str, str]] | str = await data.api.translations()
        info: dict[str, Any] | str = await data.api.info()
    except EbacError as err:
        translations = info = f"(no answer: {err})"
    return {
        "url": entry.data.get(CONF_URL),
        "options": dict(entry.options),
        "ebac": info,
        "translations": translations,
        "reading": {
            "translation": data.translation,
            "title": data.title,
            "missing": data.missing,
            "books": len(data.book_list),
            "read_on": data.read_on,
        },
        "assist_may": {
            "change": data.allow_change,
            "add": data.allow_add,
            "remove": data.allow_remove,
            "language": data.language,
            "source": data.source,
        },
        "voice": {
            "speaks_with": speak_with(hass, entry.options),
            "words_said_another_way": len(data.said),
        },
        "places_kept": len(data.places),
        "questions_waiting": len(data.pending),
    }
