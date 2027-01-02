# Aircraft-to-Profile-to-Device Map

Baseline: `userconfig_v3.xml` (2026-12-24). Device IDs are in `device_registry.md`. Tokens and naming are in `naming_conventions.md`.
Profiles in use: `Auto User` and `User Default`.
Sims in use: MSFS 2024, X-Plane 12, DCS (Configurator only; not yet set up in TelemFFB).

## MSFS (MSFS 2024)

| Aircraft (regex) | Token | Class | Profile | Device | Grip | Configurator config | Limiter | Customized settings |
|---|---|---|---|---|---|---|---|---|
| A320neo.* | A320neo | JetAircraft | Auto User | Rhino | MA3F | MA3F_X15YF17A22 | X15YF17A22 | `trim_following` = true. No force tuning. |
| A2A Piper PA-24.* | PA24 | PropellerAircraft | Auto User | Moza | MA3F | n/a (Moza base) | n/a |  damper_force 0.2, inertia_force 0.2 (damper/inertia overrides on), elevator_droop_moment 0.1, max_elevator_coeff 0.85, max_aileron_coeff 1.0, engine_rumble_lowrpm_intensity 0.056 (GUI 16%), engine_rumble_highrpm_intensity 0.0315 (GUI 9%), runway_rumble_intensity 0.24 (GUI 6%) |
| Black Square Baron 58.* | Baron58 | PropellerAircraft | Auto User | Moza | MA3F | n/a (Moza base) | n/a | aileron_expo 0.4, elevator_expo 0.4, damper_force 0.24, inertia_force 0.24 (damper/inertia overrides on), elevator_droop_moment 0.18, engine_rumble_highrpm_intensity 0.0175 (GUI 5%), engine_rumble_lowrpm_intensity 0.0315 (GUI 9%), gear_buffet_intensity 0.088, gear_motion_intensity 0.088, runway_rumble_intensity 0.56 (GUI 14%), max_aileron_coeff 1.0 |
| Cirrus SR22T.* | SR22T | PropellerAircraft | Auto User | Rhino | MA3F | MA3F_X15YF17A22 | X15YF17A22 | aileron_expo 0.5, elevator_expo 0.5, damper_force 1.0, inertia_force 1.0, friction_force 0.05 (damper/inertia/friction overrides on), elevator_spring_gain 0.6, elevator_droop_moment 0.0, elevator_prop_flow_ratio 0.0, spring_mode CENTER, gear buffet and motion effects off, max_aileron_coeff 1.0, trim follow: use curve Y = true, stick position "Stays Centered" (curve recorded 2026-08-25, 3 speeds) |
| DA40-NG.* | DA40NG | PropellerAircraft | Auto User | Rhino | MA3F | MA3F_X15YF17A22 | X15YF17A22 | custom X axis `L:INPUT_AILERON` and custom Y axis `L:INPUT_ELEVATOR` (both enabled), raw_x/y_axis_scale 1, elevator_droop_moment 0.0, engine_rumble_lowrpm_intensity 0.0175, gear buffet and motion effects off (intensity 0.0), trim follow: use curve Y = true, stick position "Follows Trim" (curve recorded 2026-08-21, 4 speeds), vpconf = MA3F_X15YF17A22.vpconf |
| DA42-VI.* | DA42VI | PropellerAircraft | Auto User | Rhino | MA3F | MA3F_X15YF17A22 | X15YF17A22 | vpconf = MA3F_X15YF17A22.vpconf. Note: "mine". |

## X-Plane (X-Plane 12)

| Aircraft (regex) | Token | Class | Profile | Device | Grip | Configurator config | Limiter | Customized settings |
|---|---|---|---|---|---|---|---|---|
| Cirrus SR-22.* | SR22 | PropellerAircraft | Auto User | Rhino | MA3F | MA3F_X15YF17A22 | X15YF17A22 | aileron_spring_gain 0.4, elevator_spring_gain 0.4, elevator_droop_moment 0.0, spring_mode CENTER, prop rumble off, gear buffet and motion effects off |
| C90B.* | C90B | TurbopropAircraft | User Default | Moza | MA3F | n/a (Moza base) | n/a | damper_force 0.3, inertia_force 0.25 (damper/inertia overrides on), elevator_droop_moment 0.25, engine_rumble_highrpm 2200, highrpm intensity 0.0175, lowrpm intensity 0.028, flaps_motion_intensity 0.084, engine_jet_rumble_enabled false (jet_engine_rumble_freq 35 hz is inactive), max_aileron_coeff 1.0 |

## DCS (NOT YET CONFIGURED in TelemFFB)

No DCS entries exist in TelemFFB yet. Do not invent sim names, model regexes, or parameters. Update this table from the real entries TelemFFB writes after DCS is set up.

| Module | Token | Device | Grip | Configurator config | Status |
|---|---|---|---|---|---|
| F/A-18C | FA18C | TBD | TBD | TBD | Not configured |
| F-16C | F16C | TBD | TBD | TBD | Not configured |
| F-14B | F14B | TBD | TBD | TBD | Not configured |
| F-4E | F4E | Rhino | WarBRD | WarBRD_F4E (file WarBRD_F4E_X15YF17A22.vpconf) | Configurator only (no TelemFFB); config exported, not flight tested or tuned yet |
| A-10C II | A10CII | Rhino | RSF16 | RSF16_X15YF17A22 | Configurator only (no TelemFFB); initial tuning done and flight tested |
| JA 37 Viggen | JA37 | TBD | TBD | TBD | Not configured |
| MB-339 | MB339 | Rhino | WarBRD | WarBRD_MB339 (file WarBRD_MB339_X15YF17A22.vpconf) | Configurator only (no TelemFFB); initial tuning done and flight tested |
| F-5E-3 | F5E3 | Rhino | WarBRD | WarBRD_F5E3 (file WarBRD_F5E3_X15YF17A22.vpconf) | Configurator only (no TelemFFB); initial tuning done and flight tested |

DCS modules are expected to use a variety of grips. Record each module's grip and Configurator config here when it is set up.

Planning notes (guidance only):
- F/A-18C: good first module and baseline reference.
- F-16C: side-stick aircraft in reality; decide what stick feel is wanted.
- F-14B and F-4E: large, heavy aircraft; main risk is overdoing effects.
- A-10C II: watch gun fire and airframe effects.
- JA 37 Viggen: treat as its own tuning job.
- On the Moza, buffet, g-load, and gun effects can be very strong on the pitch axis. Test at reduced force first.

## Grips
- Rule: each aircraft uses exactly one grip. The grip is an attribute of the aircraft entry.
- Currently every configured MSFS and X-Plane aircraft uses the Moza MA3F grip. DCS A-10C II uses RSF16. DCS MB-339, F-5E-3 and F-4E are assigned WarBRD.
- Configurator config (Rhino only): the grip's generic config unless an aircraft-specific config exists. All MSFS and X-Plane Rhino aircraft currently share `MA3F_X15YF17A22`; DCS A-10C II uses `RSF16_X15YF17A22`. DCS MB-339 uses the aircraft-specific `WarBRD_MB339`, DCS F-5E-3 uses `WarBRD_F5E3` and DCS F-4E uses `WarBRD_F4E` (all plate X15YF17A22).
- A change to a generic config affects every aircraft that uses it.
- When an aircraft's grip is replaced: update the Grip and Configurator columns, add a changelog entry, and treat that aircraft's TelemFFB values as unverified until re-tested.

## Notes
- Trim-follow curves (`joystick_trim_follow_curve_y`) are generated by TelemFFB calibration. Do not hand-edit; recalibrate instead.
- Moza values are small fractions compared with Rhino values because of the force-scale difference.
- GUI to XML: engine rumble intensity GUI % x 0.35 = XML value (Moza, confirmed on Baron 9% = 0.0315 and 5% = 0.0175, PA-24 16% = 0.056 and 9% = 0.0315). Runway rumble intensity GUI % x 0.04 = XML value (Moza, confirmed on Baron 14% = 0.56, PA-24 6% = 0.24). max_elevator_coeff maps 1:1 (85 = 0.85). Each effect scales differently, so check the saved XML for other parameters and for the Rhino.
