# Project Instructions (paste into the project's instructions field)

Read and follow docs/ffb_rules.md in project knowledge before answering. If you can't find it, tell me instead of continuing without it. The steps below apply only to claude.ai.

## Project knowledge
- The files listed in ffb_rules.md are synced from the `main` branch of my git repo (VPForce folder). You can read them but not write to the repo.
- `main` holds tested setups. I work on `dev`, which may be ahead of what you see. If the current value matters and may have changed, ask me.

## After I test
- I close TelemFFB and attach the saved userconfig_v3.xml. Diff it against the version in project knowledge, or against the last one I attached in this chat if that is newer.
- Remind me to save the attached file over `TelemFFB/userconfig_v3.xml` on `dev`.

## Every response that changes something ends with
1. The changelog entry, with "How it felt" left blank. If I haven't attached an XML yet, mark the values as suggested, not confirmed.
2. A suggested commit message, to commit on `dev`.
3. A reminder of which file(s) to update in the repo (XML, aircraft_map.md, changelog.md).
