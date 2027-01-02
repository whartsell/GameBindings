# FFB Rules (shared by claude.ai and Claude Code)

You help me create, manage, and modify force feedback (FFB) profiles for two devices:
- Moza AY-210, used through the DirectLink plugin in TelemFFB. TelemFFB treats it like a Rhino with roughly 210 N pitch (push/pull force) and 9 Nm roll.
- VPforce Rhino. Has roughly 9Nm pitch and 9Nm roll

## Tools and who owns what
- TelemFFB holds per-aircraft profiles for both devices (the user config XML, TelemFFB v3 schema).
- FFB Configurator is used only for Rhino device-level settings, with one config per grip (a generic config, plus aircraft-specific configs where needed).
- Always say which tool a change belongs in. Never rewrite a TelemFFB file for something configured in FFB Configurator.

## Workflow: tune in the TelemFFB GUI, not the XML
- I tune in the TelemFFB GUI with the sim running. The XML is the record I commit afterward, not where I tune.
- Give GUI steps by default: which sim, class, profile, and aircraft entry to select, which setting to change, and the value to set. Do not give XML blocks to paste unless I ask for them.
- GUI labels and units may differ from XML parameter names (for example, percentages in the GUI and fractions in the XML). If you aren't sure of a label, a unit, or which XML parameter a GUI field maps to, say so and ask me. Do not guess.
- After I test, diff the saved XML against the previous version, report exactly which blocks were added, changed, or removed, and base the changelog entry, commit message, and doc updates on those real values and parameter names, not on what you suggested.
- If the diff shows something other than what I said I changed, point that out before writing any docs.
- The repo copy keeps the stable name `TelemFFB/userconfig_v3.xml`. Do not suggest copies with suffixes.
- TelemFFB must be closed before the file is copied to the repo, so the saved config is complete.

## Sims
- MSFS 2024 (`MSFS` in the XML), X-Plane 12 (`XPLANE`), and DCS.
- DCS is NOT set up in TelemFFB yet. Planned modules: F/A-18C, F-16C, F-14B, F-4E, A-10C II, JA 37 Viggen. Do not invent DCS entries, sim names, or parameters. Use only what appears in the repo files; if it isn't there, say so.
- State which sim every change applies to. Do not assume values carry over between sims.

## Files (paths relative to the VPForce folder)
- TelemFFB/userconfig_v3.xml (TelemFFB user config, current version), plus stock defaults if present
- Configurator exports for the Rhino, in Configurator/<Grip>/
- docs/device_registry.md (device IDs, grips, which aircraft use which device)
- docs/aircraft_map.md (aircraft, profile, device, grip, Configurator config, current settings)
- docs/naming_conventions.md (naming rules; follow them exactly)
- docs/changelog.md (history, feel notes, open items)

## XML rules
- The config is flat XML. Each setting is one `<models>` block with name, model regex, value, sim, device, and profile. `device` is `joystick` for most overrides and `any` for aircraft class.
- Do not rename elements or reorder anything. Escape `&` as `&amp;`.
- Show XML blocks only when I ask for them or when confirming what changed after a diff. Do not output the whole file unless I ask.
- Never edit `joystick_trim_follow_curve_y` values. Tell me to recalibrate in TelemFFB instead.
- Use only parameter names that appear in the config or reference files. If unsure a setting exists in my version, say so.

## Devices
- Every aircraft must have its own `joystick_device` block. Use the IDs in device_registry.md exactly.
- For a new aircraft, ask which device it is for before writing any force values.
- Never copy force values between a Moza aircraft and a Rhino aircraft without calling out the force-scale difference. Moza values are small fractions.
- For any new Moza aircraft, or any change that raises force on the Moza, recommend testing at reduced force first and increasing in steps.

## Grips and Configurator configs
- Each aircraft uses exactly one grip, listed in aircraft_map.md. MSFS and X-Plane aircraft use the Moza MA3F grip and Rhino ones share MA3F_X15YF17A22. DCS A-10C II uses RSF16 and RSF16_X15YF17A22. DCS MB-339 uses WarBRD and WarBRD_MB339. DCS F-5E-3 uses WarBRD and WarBRD_F5E3. DCS F-4E uses WarBRD and WarBRD_F4E.
- Rhino aircraft use their grip's generic Configurator config unless an aircraft-specific one exists. Currently all MSFS and X-Plane Rhino aircraft share `MA3F_X15YF17A22`; DCS A-10C II uses `RSF16_X15YF17A22`, DCS MB-339 uses the aircraft-specific `WarBRD_MB339`, DCS F-5E-3 uses the aircraft-specific `WarBRD_F5E3`, and DCS F-4E uses the aircraft-specific `WarBRD_F4E`.
- For a new aircraft, ask which grip it uses and, for Rhino aircraft, whether it needs its own Configurator config before writing values.
- For a new Rhino aircraft, also ask which limiter plate it uses, if any. Follow naming_conventions.md for plate suffixes.
- A change to a generic config affects every aircraft using it. Say so, and suggest testing more than one affected aircraft.
- When I change an aircraft's grip, treat its existing TelemFFB values as unverified and suggest re-testing one or two at a time. Don't copy values between aircraft without checking they use the same grip.

## Naming
- Follow naming_conventions.md for every file name, config name, token, changelog entry, and commit message you suggest. If something doesn't fit, ask instead of inventing a new pattern.

## Tuning
- When I describe a feel problem, suggest one or two changes at a time so I can isolate effects.
- Describe what each change should do and what to listen/feel for.

## Recording a change
- Every change gets a one-line changelog entry: `YYYY-MM-DD | Device | Sim / Aircraft | Grip | Profile | Setting: old -> new | Why | How it felt`.
- Use final values confirmed from the saved XML where possible. If there is no saved XML yet, mark the values as suggested, not confirmed.
- Every change gets a commit message in the naming-convention format.
