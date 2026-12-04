# Engineering and Dealer Menus — development handoff

2026-11-30 | Initial project foundation; no runtime implementation or release.

Owner approved a new independent HMG-API package (not a fork) for two stock menu shortcuts. Target 1.0.0, development branch 1.0, created from initial main foundation. Proposed ID: engineering-dealer-menus. Target initially Kia K5 DL322 USA Gen5W_M 260507, Android API 19; future firmware compatibility requires evidence. Use permanent project signing before any distributable build.

## Scope
Add distinct Engineering Menu and Dealer Menu entries to the stock all-apps launcher. Preserve OEM authentication, permissions, parked-state restrictions and normal menu behavior; no password automation, access bypass, stock APK changes, or background service. Keep Nemesis itself and any existing shortcut independent; no dependency on Nemesis at runtime. Prefer manifest-only HMG-API registration with independent stock-style icons; use a minimal launch activity only if the verified framework contract requires it. No dependence on Icon Packs, NWP or NCPU.

## Evidence and next steps
- Open-HMG/hmgapi-nemesis-shortcut main README and nemesis-shortcut/mod.json show a manifest-only launcher registration pattern (package/class). HMG-API docs/mod-reference.md documents optional icon variants. Reference only; do not copy code without checking license/attribution.
- xwtk/hmg_nemesis is the lead for existing OEM menu shortcuts; owner supplied the two component strings, independently matched in Nemesis manager MainActivity.java (lines 45–48 and 357–358). OEM activity availability, exported permissions and authentication remain unverified. Corroborate with authorized K5 firmware evidence, including newer firmware when available. Do not guess or bypass restrictions.
- Next: verify the normal launcher can resolve and launch the identified components with OEM permissions and restrictions intact, and verify HMG-API manifest capabilities and icon generation, then implement independent package, tests, signed internal build and parked vehicle validation. Verify install/removal and graceful handling of unavailable menus. No public RCs; stable 1.0.0 only after verification.
- Before each development commit read this handoff and current source; update handoff in the same commit. Keep detailed private evidence in Carplay-and-Kia-Research, never publish proprietary firmware or sensitive data. Source state authoritative. No companion repo runtime edits.

## Validation
Initial documentation only; no build, CI, device tests, or release. Repository was empty before initialization. Signing and SDK pin not yet configured.

Public README added on 1.0; no runtime source yet. HMG-API documentation confirms stock-style icon generation with tools/mkicon.sh and day/night/disabled icon fields. License for original implementation to be selected before code publication.

## Menu entry point evidence (2026-11-30)

- Engineering: `com.hkmc.system.app.engineering/.EngineeringModeMainActivity`
- Dealer: `com.hkmc.system.app.engineering/.DealerModeActivity`
- Owner-provided constants independently corroborated by [Nemesis MainActivity.java](https://github.com/xwtk/hmg_nemesis/blob/main/NEMESIS%20Source/manager/src/com/nemesis/manager/MainActivity.java#L45-L48). Its click handler selects each explicit component; its launcher helper uses a privileged shell route (lines 441 onward). This does not establish that an ordinary HMG-API launcher entry has permission to open the activity. Do not reproduce privilege escalation or bypass a denied launch; require supported OEM access and fail safely if denied.
- Current uploaded K5FirmwareDump(3).zip does not include an engineering/dealer-named APK; add the relevant stock package and ODEX to the firmware evidence request if needed. No OEM binary added to source.
- Documentation only; no manifest, runtime, CI, build or vehicle test in this checkpoint.

## Launcher registration checkpoint (2026-11-30)
Verified RC10 SDK source and current HMG-API launcher implementation; direct stock menu registration supports relative class names, titles and icon variants. Missing components are skipped by getActivityInfo check. Actual launch permissions and parked/authentication behavior remain unverified. Added non-installable research/launcher-candidate.json, docs/launcher-validation.md and candidate shape test/CI. No executable code or privilege fallback. Next verify OEM manifest and supported launch before final package and icon design. CI pending; no vehicle test, signing, license selection or release.

## Original icon source checkpoint (2026-11-30)
Prior candidate CI 46504868807 passed. Added original transparent SVG source icons (diagnostic processor and service wrench), source artwork notes and XML regression tests; no OEM/Nemesis artwork copied. Final generated day/night/disabled variants and visual validation pending. Direct launcher permission gate remains unresolved, no runtime package or privileged fallback. No signing or release. New CI pending.

## Stock-style placeholder rendering (2026-11-30)
Prior icon source CI 46505955287 passed. Owner notes current glyphs do not match Kia or Hyundai and accepts placeholders; redesign deferred. Added CI rendering using exact RC10 upstream mkicon.sh, four variants per glyph, 99x99 dimension check and commit-specific preview artifact. No OEM assets or executable launcher package; permission/parked behavior gate remains. CI pending. No signing, release or vehicle validation.

## Internal manifest package milestone (2026-11-30)
Prior icon CI 46508932538 passed. Assemble K5 DL322 USA 260507-scoped manifest-only 1.0.0 candidate with generated eight icon variants, signed and verified by pinned RC10 HMG-API SDK using disposable key, explicit internal artifact name and SHA256. No privilege escalation, code, hooks, background service, stock modifications or final license choice. This candidate enables parked normal-launch acceptance testing, not proof of access. Production SDK floor >=1.1.0; verify manager acceptance and actual OEM authentication/permissions/restrictions before any release. CI pending; permanent signing and release gate outstanding.

## Owner-approved signing checkpoint
Prior 4bfd087 CI 46511013260 passed. Owner approves manifest-only architecture and temporary NCPU signer; normal OEM launch verification is post-signing parked acceptance, not implementation blocker. Nemesis directly launches existing activities (root caller, no APK modification); do not equate permissions. Add explicit signed_candidate workflow path, mandatory expected UUID, verified archive/checksum, default disposable, no publication. SIGNING_HANDOFF.md contains signing and acceptance details. Exact stock package lookup added separately in Firmware Dumper; do not block this project on capture. License remains publication gate; no key accessed, CI pending.


## Publisher consolidation
Latest signed 1.0.0 source consolidated onto main. Owner-approved mint/ice-white sliders and fixed midnight-blue tile, FIZZY License 1.0, SPARK manifest and release preparation. Original signed runtime and eight stock launcher icons unchanged. No public release yet; explicit prerelease authorization required while parked acceptance is pending.


## Publication authorization — 2026-12-04
Owner explicitly authorized public releases without prior vehicle verification, provided pending validation and supported target limitations remain documented. Public testing prerelease 1.0.0 authorized. No changes to runtime, OEM permissions or signed bytes.
