# FFB configs (Claude Code)

Shared rules: @docs/ffb_rules.md

## Paths
- Live TelemFFB XML: "C:\Users\will\AppData\Local\VPForce-TelemFFB\userconfig_v3.xml"
- Repo copy: TelemFFB/userconfig_v3.xml
- Configurator exports: Configurator/<Grip>/

## Starting a session
- Check git status and tell me about uncommitted changes.
- Switch to dev (create it from main if it doesn't exist). Bring it
  up to date with main.
- Read docs/aircraft_map.md and the open items in docs/changelog.md.

## After I tune in TelemFFB
1. Wait until I say TelemFFB is closed.
2. Copy the live XML over the repo copy. Never write to the live file.
3. Diff against the last commit. Report added, changed and
   removed blocks.
4. If the diff doesn't match what I said I changed, stop and ask.
5. Draft the changelog line, aircraft_map.md updates and commit
   message. Ask me how it felt if I haven't said.

## After a Configurator change
- I export over the .vpconf in the repo. Diff it and list the
  affected aircraft.

## Git
- Work and commit on dev. Never commit directly to main.
- Show me the diff and wait for my OK before committing.
- Merge dev into main and push only when I say it flies well.
- Switching branches never touches the live XML. Ask before restoring it.
- After main is pushed, remind me to click "Sync now".
