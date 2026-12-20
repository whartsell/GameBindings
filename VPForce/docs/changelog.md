# FFB Changelog

Newest entries at the top. One entry per change or tuning session.

## Entry format

`YYYY-MM-DD | Device | Sim / Aircraft | Grip | Profile | Setting: old -> new | Why | How it felt`

## Entries
2026-12-20 | Both | All | n/a | n/a | Project instructions: tuning workflow changed to GUI-first with XML diff afterward; XML-paste default removed | Avoid repeating GUI vs XML instructions; avoid logging guessed parameter names | n/a
2026-12-19 | Moza | MSFS / PA24 | Moza_MA3F | Auto User | max_elevator_coeff: default (55%) -> 0.85, max_aileron_coeff: default (27%) -> 1.0 | Pattern forces felt too light; monitor showed 44% total elevator gain at 180 mph with the elevator at 70% | Great in pitch at 0.85; roll feels good at 1.0
2026-12-19 | Both | All | Moza_MA3F | n/a | Docs corrected: PA24 aircraft_map row repaired, PA-24 open item updated, missing PA24 damper/inertia/droop entry added | Keep the knowledge base consistent with the XML | n/a
2026-12-19 | Moza | MSFS / PA24 | Moza_MA3F | Auto User | damper_force: default -> 0.2, inertia_force: default -> 0.2 (damper/inertia overrides off -> on), elevator_droop_moment: default -> 0.1 | First tuning pass for a Comanche 250: smooth, moderate stabilator feel | 
2026-12-19 | Both | All | n/a | n/a | Naming conventions added (naming_conventions.md); Configurator configs named `<Grip>_generic` / `<Grip>_<Sim>_<Aircraft>` | Consistent names ahead of DCS and more grips | n/a
2026-12-19 | Rhino | MSFS, X-Plane / all Rhino aircraft | Moza_MA3F | All | Configurator config recorded: all Rhino aircraft share the generic MA3F config (starting from scratch); aircraft-specific configs will be added as needed | Track Configurator configs | n/a
2026-12-19 | Both | MSFS, X-Plane / all | Moza_MA3F | All | Grip recorded: all configured aircraft use the Moza MA3F grip; grip columns added to aircraft_map.md | Track grips per aircraft ahead of DCS | n/a
2026-12-19 | Both | All | Moza_MA3F | All | Baseline recorded from `userconfig_v3_1.xml`; every MSFS and X-Plane aircraft pinned to a device | Initial project setup | n/a
2026-12-19 | n/a | DCS | n/a | n/a | DCS listed as not configured; six planned modules recorded in aircraft_map.md | Planning | n/a

## Open items

- DCS: not set up in TelemFFB. Setup order suggestion: F/A-18C first, then F-16C, F-14B, F-4E, A-10C II, JA 37 Viggen. Decide device, grip, and Configurator config per module before writing any force values.
- DA40-NG (Rhino): trim-follow curves look nearly flat (most `offs` values around 0.00x, even at 110 and 125.8 kt). Possibly recorded without stick movement. Recalibrate and compare with the SR22T curves.
- A2A PA-24 (Moza): damper/inertia, droop, and max elevator/aileron coefficients tuned (2026-12-19). Remaining: engine rumble, runway rumble, gear and flap effects, expo, trim-follow calibration. Test at low force first.
- Baron 58 (Moza): runway_rumble_intensity 0.56 is high relative to its other effects. Check feel, especially on roll (9 Nm).
- C90B (X-Plane, Moza): jet_engine_rumble_freq has no effect while engine_jet_rumble_enabled is false. Remove it or enable the effect.
- DA40-NG (Rhino): gear effects are both disabled and set to 0.0 intensity. Redundant but harmless.
