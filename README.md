# EBaC for Assist

Bible verses read aloud by Home Assistant's voice assistant, Assist, from [EBaC (Electronic Bible and Concordance)](https://github.com/neilbrookins/ebac). Say "John 3:16" and hear the verse; then "next verse".

EBaC is a Bible reader and concordance, written by Neil G. Brookins since 1992: any passage by book, chapter and verse, and every verse with a word, in any of the translations you add (from GitHub and Project Gutenberg, in many languages). This integration brings it to Assist: reading, searching, and changing or adding translations, by voice.

**Use cases:** reading a passage aloud while your hands are busy, in the kitchen or the workshop; looking up where a verse is ("search the Bible for jesus wept"); following a reading plan, a chapter a morning, on a speaker by the bed; reading with someone who can't see the screen well; or hearing a verse in another translation to compare.

This integration needs the **EBaC app** ([github.com/neilbrookins/ebac-ha-app](https://github.com/neilbrookins/ebac-ha-app)), version 2.7.0 or later, which runs EBaC itself. (Or any web server running EBaC's `ebac-api`.)

## Installing

1. Install the EBaC app, if you haven't, and start it: **[installing the EBaC app](https://github.com/neilbrookins/ebac-ha-app#installing)** has a button that adds it to your Home Assistant in one click, and the steps after it. (Already have it? Make sure it is version 2.7.0 or later, under **Settings → Apps → EBaC**.)
2. Press this button to open the integration in your Home Assistant's Marketplace (HACS before Home Assistant 2026.11), then download **EBaC (Electronic Bible and Concordance)**:

   [![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=neilbrookins&repository=ebac-ha-integration&category=integration)

   The first time, it asks for your Home Assistant's address. As EBaC isn't in Marketplace's own list yet, it is added as a custom repository, which Marketplace does only with Home Assistant connected to GitHub (it asks, once). If the button doesn't work for you, add it by hand: in Marketplace (or HACS), open the menu (⋮) → **Custom repositories** (or **Add by link**), add `https://github.com/neilbrookins/ebac-ha-integration` as an **Integration**.
3. With HACS (Home Assistant before 2026.11), restart Home Assistant. With Marketplace (2026.11 and later), a new integration needs no restart: go on to step 4. (Updating it later does still need a restart, either way.)
4. Under **Settings → Devices & services**, EBaC is shown as discovered: press **Add** and **Submit**. (If it isn't, press **Add integration**, choose EBaC, and keep the address filled in.)
5. Choose the translation to read from (the King James Version is offered first), where to add translations from and the language to add them in (scrollmapper/bible_databases and English unless you choose others), and what Assist may do beyond reading (see [What Assist may do](#what-assist-may-do)). Press **Submit**. You can change these later, under **Configure**.

## What to say

| Say | Hears |
|---|---|
| "John 3:16", "John three sixteen", "Genesis one colon one" | that verse |
| "First Corinthians 13:4 to 7" | those verses |
| "Psalm 23", "read Genesis" | the first verses of the chapter or book |
| "Jude 3" | Jude 1:3 (a book of one chapter) |
| "next verse", "previous verse" | the verse after or before the last one heard |
| "Jacob introduction", "the introduction to Alma chapter 5" | the text before a chapter's verse 1, where a text has it (such as a book's heading and summary in the Book of Mormon, added with the EBaC app's **A**, then **P**) |
| "repeat verse", "read that again", "one more time" | the last verses again |
| "read on", "keep reading" | the next few verses |
| "search the Bible for jesus wept 0" | how many verses have those words; one is read, several are listed, five at a time: "1, Matthew 26:75; 2, Mark 14:72; 3, John 11:35" |
| "result two", "the second result" | that result, which "next verse" and "previous verse" then go on from |
| "next result", "previous result" | the result after or before the one you are at |
| "more results", "earlier results" | the next or previous five in the list |
| "back to the results" | the list again, where you left it, as **x** on EBaC's screen |
| "next chapter", "previous chapter", "start of the chapter" | the first verses of that chapter, on into the next book after a book's last |
| "next book", "previous book", "start of the book" | the first verses of that book |
| "read back" | the verses before, as many as "read on" reads |
| "change translation to KJVA", "switch to the Lexham translation" | reads from that translation from now on, in the whole house (if allowed) |
| "which translation is this?" | the translation in use, and the others installed (only the one in use, if changing isn't allowed) |
| "which translations are added?" | the translations installed |
| "what's the license of this translation?" | the license agreed to when it was added |
| "what version of EBaC is this?" | EBaC's version, and where to get help |
| "use Spanish translations", "manipulate translations Spanish" | the language "add translation" looks in, from now on (if adding is allowed) |
| "use Gutenberg translations", "use translations from Thiago Bodruk", "use scrollmapper translations" | the source "add translation" looks in, from now on (if adding is allowed) |
| "which languages are there?", "what translations are there (in Spanish)?" | what can be added, ten at a time: "more languages", "more translations" |
| "add translation LITV", "add the Lexham translation" | its license, then "do you agree?": "yes" adds it (if allowed) |
| "remove translation LITV" | "are you sure?": "yes" removes it (if allowed) |

Books may be said as "First Samuel", "1st Samuel", "1 Samuel" or "I Samuel"; numbers as digits, words ("one hundred nineteen", "a hundred and nineteen") or Roman numerals (speech to text often writes "Genesis I colon I"). Each voice device (a speaker, a phone) keeps its own place, so "next verse" goes on from what that device last read.

A translation is named by its short name (letter by letter is fine: "K J V A") or words of its title ("King James", "Reina Valera"); if the words fit more than one, it asks which, and changes nothing. Only translations added in the EBaC app can be chosen. After a change, "next verse" goes on from the same verse in the new translation.

A search is in EBaC's own syntax, where words alone are a phrase: "search the Bible for faith hope charity" finds verses with those words together. As on EBaC's screens, a search has two levels: its list of results, and the verse you picked from it, read with the verses around it. Each device keeps both: going on through a passage doesn't lose your place in the list. After the translation is changed, the list is the same words searched again in the new one.

A search by voice is EBaC's own syntax said literally ("search the Bible for jesus wept 0"): its operators aren't English words, so that "and" can be searched for as a word.

## What Assist may do

Anyone who can talk to a voice assistant, a speaker in a room or the Home Assistant app, can use what you allow here, with no user name or password. So beyond reading and searching, each is off unless you check it, at setup or under **Configure**, and each needs the one above it (**Submit** says so if not):

| Checkbox | The risk |
|---|---|
| **Allow Assist to change the translation** | someone could switch to a translation you keep private (your own diary, imported as one) and hear it read aloud |
| **Allow Assist to add translations** | none to the disk: adding stops while less than 1 GB is free (EBaC app 2.10.4 or later) |
| **Allow Assist to remove translations** | someone could delete a translation you paid for, such as the NIV |

With changing off, Assist reads only the translation chosen under **Configure**, and names no other. Adding and removing also need the EBaC app's own options, **Allow voice to add translations** and **Allow voice to remove translations** (under **Settings → Apps → EBaC → Configuration**), because the app's address can be reached by anything on Home Assistant's internal network.

**Upgrading from 0.4 or earlier:** every box starts off, changing the translation too, which earlier versions allowed by voice. Check it under **Configure** to allow it again.

### Adding and removing by voice

Adding is one step when the source and language are already the ones you want: "add translation LITV" looks only there (scrollmapper/bible_databases, in English, unless chosen otherwise; "use Gutenberg translations" and "use Spanish translations" change them, for the whole house, and they stay until changed again). So adding several from the same place is just "add translation NIV", then "add translation NLT".

The three sources: **thiagobodruk/bible** on GitHub (names end in -TB), **scrollmapper/bible_databases** on GitHub (names end in -SM), and **Project Gutenberg** (names end in -PG), by ebook number ("add translation 8294") or name ("add translation DRC"): only the texts EBaC knows how to read (17, the Book of Mormon; 1581, Douay-Rheims; 8294, the World English Bible; 16955, the Qur'an in three translations). The ending only says where a translation came from, so you don't say it: "NIV" is NIV-TB, "LITV" is LITV-SM. (One added from scrollmapper/bible_databases before its names had -SM keeps its old name, WLC say, until removed and added again.) Removing needs no source: each translation is removed by the importer that added it. A name that fits several translations gets them listed.

1. Assist reads the translation's license and asks whether you agree.
2. Answer "yes" or "no". On a voice speaker, say the wake word first, as for any command: Assist doesn't keep listening after a question when it answers with its own sentences (Home Assistant, as of October 2026). The question waits five minutes, for the same speaker or phone.
3. Adding takes a minute or two (the download, then the index). Assist says it has started; when it is done, a voice speaker announces it, and the Home Assistant app gets a notification. The new translation is then the one read from, here only: the EBaC app still starts with its own. If adding fails, it shows under **Settings → Repairs**, saying why. A failed add leaves nothing behind, so the repair is a notice: open it and press **Submit** to clear it. Adding that translation, or removing it, clears it too.

The same version of a translation already added isn't downloaded again: remove it first. Removing asks "Are you sure?" first. EBaC's own translations, such as the King James Version, can't be removed. If you remove the translation in use, Assist reads from the EBaC app's first translation instead, and says so.

## Examples

A chapter read aloud at a set time, on a voice speaker (its media player, `media_player.kitchen_speaker` here), with EBaC voice:

```yaml
automation:
  - alias: "Morning reading"
    triggers:
      - trigger: time
        at: "07:00:00"
    actions:
      - action: conversation.process
        data:
          text: "Psalm 23"
          language: en
        response_variable: reading
      - action: tts.speak
        target:
          entity_id: tts.ebac_voice
        data:
          media_player_entity_id: media_player.kitchen_speaker
          message: "{{ reading.response.speech.plain.speech }}"
```

Any sentence in [What to say](#what-to-say) works as `text`, such as "next chapter" for a chapter a day from where it left off. (`conversation.process` in an automation has no speaker or user, so it keeps a place of its own: "next chapter" goes on from the last chapter it read.)

A button on a dashboard that reads the next verse, by the same action, or a voice command of your own (Settings > Automations > a **Sentence** trigger) that runs it.

## Options

Under **Settings → Devices & services → EBaC → Configure**: the translation to read from (any added in the EBaC app), how many verses "read on" reads, where to add translations from and the language to add them in, the voice for "EBaC voice" (below), and the three checkboxes above.

## EBaC voice

Some words can't be read aloud as they are written. יהוה, the divine name with no vowel points, is read as "yo" by a Hebrew voice, and skipped or garbled by others. EBaC keeps a short list of such words and what to say for them (יהוה as "Adonai": the file `said` in EBaC).

Assist shows the same text it speaks, so the words aren't changed in EBaC's answer: what you read stays as the text has it. Instead, the integration adds a voice, **EBaC voice**, which says the words on the list the other way and hands everything to a voice you already have:

1. Under **Configure** (above), choose the voice it speaks with: Home Assistant Cloud, Piper, or another. If you choose none, Home Assistant Cloud's is used (else Piper's).
2. Under **Settings → Voice assistants**, open a voice assistant and choose **EBaC voice** as its text-to-speech. Its language and voice there are the chosen voice's own, so pick them as before.

Everything that voice assistant says goes through EBaC voice, but only the words on the list change; the rest sounds as before.

## How it works

At setup, the integration asks EBaC for the translation's books and the ways numbers are said, and writes `custom_sentences/en/ebac.yaml` in your configuration folder from them: Assist's sentences for EBaC. (Home Assistant has no other way for an integration to add sentences.) Because the sentences name only real books and numbers, they don't take over other commands. The file is written again when the integration starts or its options change, and removed with the integration; put sentences of your own in another file.

The EBaC app answers on port 8080 of Home Assistant's internal network only, so nothing outside Home Assistant reaches it; it only reads. The design is in EBaC's [readme.architecture](https://github.com/neilbrookins/ebac/blob/main/readme.architecture), under "Voice".

Sentences are in English for now.

## How data updates

Nothing is polled for verses: each sentence asks EBaC when it is said, and the answer is read at once. EBaC is asked for its translations, their books and the words said another way at setup, when the options change, and every five minutes to see that it still answers (and whether a translation removed or added in the app changes what is read). If it doesn't answer, Home Assistant's log says so once, and once again when it answers again; after 15 minutes, a repair says so too (below).

## Known limitations

- Sentences are in English only, for now: the books' English names, as each translation's data has them. A translation in another language is read in its own language, by a voice that speaks it (Settings > Voice assistants).
- Assist doesn't keep listening after a question it asks itself ("Do you agree?"): say the wake word before "yes" (Home Assistant, as of October 2026).
- One EBaC per Home Assistant: the integration can be set up once.
- Each voice device keeps its own place; Assist used from the app or a browser, with no voice device, keeps one place per user.
- A search is in EBaC's own syntax, said literally (above).

## Supported versions

The EBaC app 2.7.0 or later (adding and removing by voice need 2.10.4 or later); or any web server running EBaC's `ebac-api` and `ebac-admin` from the same version of EBaC. Home Assistant 2025.1 or later. The integration is tested daily against Home Assistant's current release and its beta.

## Changing EBaC's address

If the EBaC app moves (or `ebac-api` runs somewhere else), **Settings → Devices & services → EBaC → ⋮ → Reconfigure** asks for the new address and checks it, keeping the options and each device's place. With the app, Home Assistant normally follows its address by itself.

## Troubleshooting

- **"EBaC can't be reached"**: the EBaC app isn't started (**Settings → Apps → EBaC → Start**), or its address changed: see the log, and [Changing EBaC's address](#changing-ebacs-address).
- **A sentence isn't understood**: say it as in [What to say](#what-to-say). Each book's name is as the translation names it in English: "which translation is this?" says which is in use.
- **"The Westminster Leningrad Codex has no John"**: the translation in use doesn't have that book (the Hebrew Bible has no New Testament). Change the translation (if allowed).
- **Adding a translation by voice says it isn't allowed**: check the three boxes under **Configure**, and the EBaC app's own options (above).
- **EBaC voice says nothing**: choose a voice for it to speak with under **Configure**; it is unavailable until it has one.
- **Reporting a problem**: download EBaC's diagnostics (**Settings → Devices & services → EBaC → ⋮ → Download diagnostics**) and attach them to an issue at [github.com/neilbrookins/ebac-ha-integration/issues](https://github.com/neilbrookins/ebac-ha-integration/issues). They hold EBaC's version, its translations and your options; where anyone was reading is left out.

## Removing the integration

**Settings → Devices & services → EBaC → ⋮ → Delete**. Its sentence file is removed with it, and any repair it made. Then remove it from Marketplace (or HACS) too, if you won't use it again. The EBaC app is separate: it stays until you uninstall it (below).

## If the EBaC app is removed

Uninstalling the EBaC app deletes its storage: the translations you added, everyone's search history, its options. Back up first (**Settings → System → Backups**, a backup that includes EBaC) if you might want them back; restoring that backup brings them back.

This integration stays until you remove it too. If EBaC hasn't answered for 15 minutes, a repair under **Settings → Repairs** says so, with what to do: start the app again, reinstall it, or remove this integration. It clears itself when EBaC answers again.

## Tests

`tests/` tests the integration in a real Home Assistant, against a fake EBaC (`tests/fake_ebac.py`) that answers as ebac-api and ebac-admin do: what Assist understands (through Home Assistant's own sentence matching), what each intent answers, setup and options, the permissions, EBaC voice, adding by voice, and the repair. They run on GitHub (the **Tests** workflow) on every push, and daily against both the current Home Assistant release and its beta, so a Home Assistant change that breaks EBaC shows up before it reaches anyone. A deprecation Home Assistant reports about EBaC fails them too.

To run them yourself (Python 3.14):

```sh
pip install pytest-homeassistant
pip install -r <(python tools/test_requirements.py)
pytest
```

## License

GNU General Public License, version 2, as EBaC. See [`LICENSE`](LICENSE).
