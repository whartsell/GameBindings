# FFB Changelog

Newest entries at the top. One entry per change or tuning session.

## Entry format

`YYYY-MM-DD | Device | Sim / Aircraft | Grip | Profile | Setting: old -> new | Why | How it felt`

## Entries
2027-01-01 | Rhino | DCS / F4E | WarBRD | n/a | WarBRD_F4E spring_mapping: linear -> [-127, -2, 0, 2, 127] / [-90, -13, 0, 13, 90], x_angle: 1147/3291 -> 1142/3311, y_angle: 229/2955 -> 222/2970 | F-4E tuning and recalibration; roll centre raised from 10 to 13 after it felt a bit soft | Feels good
2027-01-01 | Rhino | DCS / F4E | WarBRD | n/a | Configurator config: none -> WarBRD_F4E (plate X15YF17A22; same values as WarBRD_X15YF17A22) | Starting point for F-4E tuning without TelemFFB | Not flown yet
2026-12-28 | n/a | n/a | n/a | n/a | Docs: consistency pass on naming_conventions.md, device_registry.md, aircraft_map.md, project_setup.md and changelog.md; Moza_MA3F_Airbus.vpconf and MSFS_SR22T.xml moved to VPForce/archive/ | Keep the docs consistent with the configs; keep old files out of the claude.ai sync | n/a
2026-12-28 | Rhino | DCS / MB339, F5E3 | WarBRD | n/a | Configurator file names: WarBRD_MB339.vpconf -> WarBRD_MB339_X15YF17A22.vpconf, WarBRD_F5E3.vpconf -> WarBRD_F5E3_X15YF17A22.vpconf (config names and values unchanged); naming rule updated | Show the plate when picking a config file | n/a
2026-12-28 | Rhino | DCS / F5E3 | WarBRD | n/a | WarBRD_F5E3 spring_mapping: linear -> [-127, -4, 0, 4, 127] / [-115, -12, 0, 12, 115], spring_mapping_y: linear -> [-127, -4, 0, 4, 127] / [-127, -16, 0, 16, 127], x_angle: 1147/3291 -> 1139/3324, y_angle: 229/2955 -> 222/2964, t50_axis_cal: 0/1024 -> 2303/2303; plate X15YF17A22 kept | F-5E-3 tuning; recalibrated after trying other plates | Pitch and roll feel great
2026-12-28 | Rhino | DCS / F5E3 | WarBRD | n/a | Configurator config: none -> WarBRD_F5E3 (plate X15YF17A22; same values as WarBRD_X15YF17A22) | Starting point for F-5E-3 tuning without TelemFFB | Not flown yet
2026-12-27 | Rhino | n/a | WarBRD | n/a | Docs: ffb_rules.md grip and Configurator notes updated for DCS MB-339 | Keep the shared rules consistent with aircraft_map.md | n/a
2026-12-27 | Rhino | DCS / MB339 | WarBRD | n/a | WarBRD_MB339 spring_mapping: linear [-126, 0, 126] / [-127, 0, 127] -> 5-point [-127, -4, 0, 4, 127] / [-115, -16, 0, 16, 115] | MB-339 tuning | Flies very well
2026-12-27 | Rhino | DCS / MB339 | WarBRD | n/a | Configurator config: none -> WarBRD_MB339 (plate X15YF17A22; same values as WarBRD_X15YF17A22) | Starting point for MB-339 tuning without TelemFFB | Not flown yet
2026-12-27 | Rhino | n/a | WarBRD | n/a | Configurator config: none -> WarBRD_X15YF17A22 (vs RSF16_X15YF17A22: grip_type 3 -> 5, global_damper_gain 35 -> 15, spring curves 5-point -> linear) | Add Virpil WarBRD grip, plated generic config | Good hands-off balance
2026-12-27 | Rhino | n/a | WarBRD | n/a | Docs: WarBRD and MB339 tokens added, naming rule added for config names over 19 characters | Register the new grip and aircraft; Configurator cut off the full MB339 name | n/a
2026-12-27 | Both | n/a | MA3F, RSF16 | n/a | Docs: Moza pitch force unit: 210 Nm -> 210 N, MA3F_X15YF17A22 scope: all Rhino aircraft -> all MSFS and X-Plane Rhino aircraft | Match the Moza spec and aircraft_map.md | n/a
2026-12-27 | n/a | n/a | n/a | n/a | Docs: shared rules moved from project_instructions.md to ffb_rules.md, CLAUDE.md added, branches: main only -> dev for work and main for tested setups | Use the same rules in claude.ai and Claude Code; keep untested setups out of the claude.ai sync | n/a
2026-12-24 | Rhino | n/a | MA3F, RSF16 | n/a | Docs: plated config calibration open item removed | Calibration checked with limiter plate installed | n/a
2026-12-24 | Rhino | n/a | RSF16 | n/a | Docs: duplicate changelog line removed, project_instructions.md grip notes updated for DCS A-10C II | Keep the knowledge base consistent | n/a
2026-12-24 | Rhino | n/a | RSF16 | n/a | Docs: device_registry.md RSF16 assignment: not assigned -> DCS A-10C II | Keep the registry consistent with aircraft_map.md | n/a
2026-12-24 | Rhino | n/a | n/a | n/a | Docs: aircraft_map.md sims line, A10CII status formatting and DA42VI vpconf note cleaned up | Keep the knowledge base consistent | n/a
2026-12-24 | Rhino | DCS / A10CII | RSF16 | n/a | Configurator config: TBD -> RSF16_X15YF17A22 (no value changes) | Baseline for A-10C II without TelemFFB | Feels good
2026-12-24 | Rhino | MSFS, X-Plane / all Rhino aircraft | MA3F | All | Configurator config: MA3F -> MA3F_X15YF17A22 (DA40NG and DA42VI vpconf point to it) | Limiter plate X15YF17A22 in use | 
2026-12-24 | Rhino | n/a | RSF16 | n/a | Configurator config: RSF16 -> RSF16_X15YF17A22, master_gain: 80 -> 95, axis_force_comp_y: 115 -> 130 | Plated config |
2026-12-24 | Rhino | All | MA3F, RSF16, VFX, Alpha | All | Config and grip names: Moza_MA3F_generic -> MA3F, RS_F16SGRH_generic -> RSF16, Virpil_VFX_F-14 -> VFX, Virpil_Alpha -> Alpha; limiter plate suffix added | Shorter names and plate tracking | 
2026-12-22 | n/a | n/a | n/a | n/a | Docs: open item added for Virpil configs | Look into naming and documentation later | n/a
2026-12-22 | Rhino | n/a | RS_F16SGRH | n/a | Configurator config: none -> RS_F16SGRH_generic.vpconf (vs MA3F generic: master_gain 60 -> 80, axis_force_comp_y 100 -> 115) | Add RealSimulator F16SGRH grip |
2026-12-22 | Rhino | MSFS / DA40NG | Moza_MA3F | Auto User | vpconf: none -> Moza_MA3F_generic.vpconf | Load the generic MA3F device config when the DA40 loads | 
2026-12-20 | Moza | MSFS / PA24 | Moza_MA3F | Auto User | runway_rumble_intensity: default (22%) -> 0.24 (GUI 6%) | Lighter single than the Baron (0.56, GUI 14%); settled by feel in the GUI |
2026-12-20 | Moza | MSFS / PA24, Baron58 | Moza_MA3F | Auto User | Docs: aircraft_map.md PA24 row updated with engine rumble values, GUI percentages added to Baron rumble values, GUI to XML mapping note added | Keep the knowledge base consistent with the XML | n/a
2026-12-20 | Moza | MSFS / PA24 | Moza_MA3F | Auto User | engine_rumble_lowrpm_intensity: default -> 0.056 (GUI 16%), engine_rumble_highrpm_intensity: default -> 0.0315 (GUI 9%) | Engine rumble pass for the Comanche's single flat-six; settled by feel in the GUI (about 1.8x the Baron's values) | Feels good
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
- A2A PA-24 (Moza): damper/inertia, droop, max elevator/aileron coefficients, engine rumble, and runway rumble tuned (2026-12-19/20). Remaining: gear and flap effects, expo, trim-follow calibration. Test at low force first.
- Baron 58 (Moza): runway_rumble_intensity 0.56 (GUI 14%) is below the 22% default but looked high next to its other effects. Check feel, especially on roll (9 Nm).
- C90B (X-Plane, Moza): jet_engine_rumble_freq has no effect while engine_jet_rumble_enabled is false. Remove it or enable the effect.
- DA40-NG (Rhino): gear effects are both disabled and set to 0.0 intensity. Redundant but harmless.
- A2A PA-24 (Moza): Engine Rumble High RPM is still at the TelemFFB default of 2800. Check it against the sim's tach and redline; if the engine never reaches 2800, the high intensity may never fully apply.
