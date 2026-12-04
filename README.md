<p align="center"><img src="artwork/tile.png" alt="Engineering &amp; Dealer Menus" width="600"></p>

# Engineering & Dealer Menus

Two independent shortcuts to the original factory menus from the Gen5W all-apps launcher, powered by [HMG-API](https://github.com/Open-HMG/HMG-API).

## Features

- Separate Engineering Menu and Dealer Menu entries, each with its own original launcher icon.
- Manifest-only registration of existing OEM activities; no executable code, hooks, background service, or modifications to stock system files.
- Independent of Nemesis, Canvas, NWP and NCPU. No additional mod required.
- OEM authentication, permissions and operating restrictions remain in effect.

## Compatibility

| Requirement | Supported target |
| --- | --- |
| Head unit | Gen5W_M, Kia K5 DL322 USA |
| Firmware | 260507 |
| HMG-API | 1.1.0 or newer |

**Testing status:** 1.0.0 has passed host CI and permanent signing. Actual stock launcher permission, activity availability and normal menu behavior have not yet been verified on the vehicle. Do not infer support for other vehicles or firmware. Test only while parked; if ordinary access is denied, stop and remove the candidate. No privilege fallback or bypass is provided.

## Installation

Use the permanently signed package, never a disposable CI artifact. Once a public release is available, choose the standalone ZIP or the USB-ready wrapper from [Releases](https://github.com/Nyx-Asteria/Engineering-and-Dealer-Menus/releases).

- For manual USB installation, place the standalone ZIP in `HMGAPI/updates/` and use HMG-API Updates. For the USB wrapper, extract to the USB root.
- Apply the package with normal HMG-API management and verify the two entries in the launcher.
- Retain normal OEM authentication and restrictions. Remove the package through HMG-API if either entry fails.
- The currently signed candidate is internal pending the documented parked validation/publication decision.

## SPARK

Add [this repository](https://github.com/Nyx-Asteria/Engineering-and-Dealer-Menus) in [SPARK](https://github.com/Nyx-Asteria/HMG-API-Utilities), or import [Spark-Manifest.json](Spark-Manifest.json). Both menu entries belong to a single installable package, `engineering-dealer-menus`. Publication assets are mapped explicitly; no separate NEMESIS installer is provided.

## Development and validation

See [HANDOFF.md](HANDOFF.md), [SIGNING_HANDOFF.md](SIGNING_HANDOFF.md) and [launcher validation](docs/launcher-validation.md). The stock-style in-car icons are separate from the original programmatically drawn SPARK artwork.

References: [HMG-API Nemesis Shortcut](https://github.com/Open-HMG/hmgapi-nemesis-shortcut) and [Nemesis](https://github.com/xwtk/hmg_nemesis) informed research only. This is an independent project, not a fork; no third-party or OEM assets are redistributed.

## License

Original project source and artwork: [FIZZY License 1.0](LICENSE). OEM applications and third-party components retain their own ownership and terms.
