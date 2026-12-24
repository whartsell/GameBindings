# Claude Project Setup (FFB Configs)

Reference for creating and maintaining the Claude project that manages Moza AY-210 and VPforce Rhino force feedback configs (TelemFFB and FFB Configurator). Naming rules are in `naming_conventions.md`.

## How it works
- The git repo (`VPForce/`) is the source of truth. The project reads it through Claude's GitHub integration.
- Claude can read the repo but cannot write to it. It gives you GUI steps, then (after you attach the saved XML) a changelog line and a commit message based on the real diff. You commit them, then sync.
- Only files (names and contents) on one branch are synced. No commit history or PRs.

## Repo layout

```
VPForce/
  TelemFFB/        # live user config XML (stable file name), optional defaults/ copy
  Configurator/
    MA3F/     # one folder per grip
  docs/            # device_registry.md, aircraft_map.md, changelog.md,
                   # naming_conventions.md, project_instructions.md, project_setup.md
```

## One-time setup

1. **Prepare the repo**
   - Create `VPForce/docs/` and put the docs files in it.
   - Create `VPForce/Configurator/MA3F/` and save the Rhino export there, named per `naming_conventions.md` (currently `MA3F_X15YF17A22.vpconf`).
   - Keep the live TelemFFB XML under `VPForce/TelemFFB/` with one stable file name. Git tracks versions; don't use `_v2` style copies.
   - Commit and push to the branch you'll sync.
2. **Create the project** in Claude (for example "FFB Configs").
3. **Paste the instructions**: copy everything under the title of `project_instructions.md` into the project's instructions field.
4. **Connect the repo**
   - In project knowledge click "+", choose GitHub, then search for the repo or paste its URL.
   - If the repo is private and Claude can't see it, grant the Claude GitHub App access (or ask your GitHub org admin).
   - Use the file browser to select:
     - the live TelemFFB XML (plus stock defaults if you keep them there)
     - the entire `Configurator/` directory
     - `docs/` (you can leave out `project_instructions.md`, since it's pasted in)
   - Skip logs, backups, and old exports. Everything selected counts toward the context limit.
5. **Verify with test questions** in a new project chat:
   - "Which device and Configurator config does the SR22T use?" Expected: Rhino, `MA3F_X15YF17A22`.
   - "What's the Baron's damper_force?" Expected: 0.24, on the Moza.
   - "Set up DCS settings for the F-14B." Expected: Claude says DCS isn't set up and asks for device and grip instead of inventing settings.

## Branch note
- The help documentation says the sync uses a specific branch but doesn't describe how to choose one.
- Safest approach: tune and commit on the default branch (likely `main`), or merge tested changes into it before syncing.
- To check which branch is being read, change a value only on the other branch, sync, and ask Claude for it.

## Day-to-day tuning loop
1. Describe the problem or change, naming the sim and aircraft (and device and grip for new aircraft).
2. Claude gives GUI steps and the values to set.
3. Change them in the TelemFFB GUI and test in the sim. On the Moza, test at reduced force first. Then close TelemFFB and attach the saved XML so Claude can diff it against the previous version.
4. Add the changelog line to `changelog.md` with how it felt. Update `aircraft_map.md` if settings changed.
5. Commit using the suggested message.
6. In the project, click "Sync now".

## When an aircraft needs its own Configurator config
1. Save it as `<Grip>[_<Sim>]_<Aircraft>[_<X><Y>].<ext>` in `Configurator/<Grip>/`.
2. In `aircraft_map.md`, change that aircraft's Configurator config from the generic config to the new file name.
3. Add a changelog entry, commit, and sync.
- A change to a generic config affects every aircraft that uses it. Test more than one before committing.

## Adding a new grip
1. Create `Configurator/<GripToken>/` with a `<GripToken>.<ext>` file. Add the token to `naming_conventions.md` and the grip to `device_registry.md`.
2. Update the Grip and Configurator columns in `aircraft_map.md` for the aircraft that use it.
3. Commit and click "Sync now". Then ask Claude whether it can see the new folder's files. If not, use the "Configure files" icon to add the folder.
- Retire unused grips by moving their folders out of the synced path (e.g. `VPForce/archive/`).

## Setting up DCS (not done yet)
1. Follow TelemFFB's own DCS setup instructions. Put them in `docs/` if they're in a file.
2. Decide device, grip, and Configurator config for each module before writing any force values.
3. Commit the updated XML with the real DCS entries and sync.
4. Ask Claude to replace the TBD rows in `aircraft_map.md` and `device_registry.md` from the actual entries.
- Planned modules: F/A-18C (start here), F-16C, F-14B, F-4E, A-10C II, JA 37 Viggen.

## Maintenance
- Resync after every commit, and before a tuning chat if you edited files outside a chat.
- If a device ID changes (USB port or driver reinstall), update `device_registry.md` and ask Claude for every XML block to change.
- Clear resolved items from the changelog's open list.
- If Claude can't read a Configurator export (binary format), record the important settings in `aircraft_map.md` so it still has the information.
