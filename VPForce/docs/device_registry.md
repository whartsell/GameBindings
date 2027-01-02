# FFB Device Registry

Source of truth for device IDs used in the TelemFFB user config XML (v3 schema).
Reference only. Do not invent or alter IDs. If an ID changes, list every affected block (see "Where each ID is used").

## Devices

### Moza AY-210 (via TelemFFB DirectLink plugin)
- TelemFFB treats it as a Rhino-style device
- Force scale: ~210 N pitch (push/pull force), ~9 Nm roll
- Config ID format: `dinput:{GUID}`
- ID: `dinput:{241127D0-A58A-11F1-8001-444553540000}`
- Configured in: TelemFFB only (profiles)
- Pitch is very strong, so effect values are small fractions. Test every new or changed value at reduced force first.

### VPforce Rhino
- Config ID format: raw HID path
- Force scale: ~9Nm pitch, ~9Nm roll
- ID (as TelemFFB displays it):
  `\\?\HID#VID_FFFF&PID_2055&MI_00#d&24b64830&0&0000#{4d1e55b2-f16f-11cf-88cb-001111000030}`
- In the XML file, `&` is escaped as `&amp;` (e.g. `VID_FFFF&amp;PID_2055`). Keep that escaping when writing blocks.
- Configured in: FFB Configurator (device-level settings, configs per grip and limiter plate) and TelemFFB (per-aircraft profiles)

## Grips
- Moza MA3F (token `MA3F`): currently used on every configured MSFS and X-Plane aircraft. Plated config exists (`MA3F_X15YF17A22`), no unplated config.
- RealSimulator F16SGRH (token `RSF16`): plated config exists (`RSF16_X15YF17A22`), no unplated config. Assigned to DCS A-10C II.
- Virpil VFX (token `VFX`): generic config exists (`VFX`). Not yet assigned.
- Virpil Alpha (token `Alpha`): generic config exists. Not yet assigned.
- Virpil WarBRD (token `WarBRD`): plated generic config exists (`WarBRD_X15YF17A22`), plus aircraft-specific configs `WarBRD_MB339`, `WarBRD_F5E3` and `WarBRD_F4E` (same plate, shown in the file names). No unplated config. Assigned to DCS MB-339, F-5E-3 and F-4E.
- More grips are expected when DCS is configured. Per-aircraft assignments live in aircraft_map.md.
- FFB Configurator configs are organized per grip in `VPForce/Configurator/<GripToken>/` (Rhino only). See naming_conventions.md.

## Limiter plates (Rhino only)
No plate = full ±22°. Plates are printed from VPforce's parametric model. Label each with its token.

| Token | Roll L / R | Pitch F / A | Used by configs |
|---|---|---|---|
| X15YF17A22 | 15 / 15 | 17 / 22 | MA3F_X15YF17A22, RSF16_X15YF17A22, WarBRD_X15YF17A22, WarBRD_MB339, WarBRD_F5E3, WarBRD_F4E |

## Sims
- MSFS 2024: `MSFS` in the XML
- X-Plane 12: `XPLANE` in the XML
- DCS: not yet set up in TelemFFB (see aircraft_map.md)

## Where each ID is used (as of 2026-12-19)

| Device | Aircraft (model regex) | Sim |
|---|---|---|
| Moza AY-210 | A2A Piper PA-24.* | MSFS |
| Moza AY-210 | Black Square Baron 58.* | MSFS |
| Moza AY-210 | C90B.* | XPLANE |
| Rhino | A320neo.* | MSFS |
| Rhino | Cirrus SR22T.* | MSFS |
| Rhino | DA40-NG.* | MSFS |
| Rhino | DA42-VI.* | MSFS |
| Rhino | Cirrus SR-22.* | XPLANE |
| (undecided) | Other DCS modules | DCS (not configured) |

A-10C II, MB-339, F-5E-3 and F-4E currently use the Rhino through Configurator only.
Every aircraft must have its own `joystick_device` block in the XML:

```xml
 <models>
  <name>joystick_device</name>
  <model>MODEL_REGEX</model>
  <value>DEVICE_ID</value>
  <sim>SIM_NAME_AS_WRITTEN_BY_TELEMFFB</sim>
  <device>joystick</device>
  <profile>PROFILE_NAME</profile>
 </models>
```

## Rules
- New aircraft: ask which device it is for before writing any force values.
- Never copy force values between a Moza aircraft and a Rhino aircraft without calling out the scale difference.
- Rhino hardware-level settings belong in FFB Configurator, not in the TelemFFB XML.
