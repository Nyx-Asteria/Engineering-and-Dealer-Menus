# Engineering and Dealer Menus — development handoff

2026-11-30 | Initial project foundation; no runtime implementation or release.

Owner approved a new independent HMG-API package (not a fork) for two stock menu shortcuts. Target 1.0.0, development branch 1.0 after initial main foundation. Proposed ID: engineering-dealer-menus. Target initially Kia K5 DL322 USA Gen5W_M 260507, Android API 19; future firmware compatibility requires evidence. Use permanent project signing before any distributable build.

## Scope
Add distinct Engineering Menu and Dealer Menu entries to the stock all-apps launcher. Preserve OEM authentication, permissions, parked-state restrictions and normal menu behavior; no password automation, access bypass, stock APK changes, or background service. Keep Nemesis itself and any existing shortcut independent; no dependency on Nemesis at runtime. Prefer manifest-only HMG-API registration with independent stock-style icons; use a minimal launch activity only if the verified framework contract requires it. No dependence on Icon Packs, NWP or NCPU.

## Evidence and next steps
- Open-HMG/hmgapi-nemesis-shortcut main README and nemesis-shortcut/mod.json show a manifest-only launcher registration pattern (package/class). HMG-API docs/mod-reference.md documents optional icon variants. Reference only; do not copy code without checking license/attribution.
- xwtk/hmg_nemesis is the lead for existing OEM menu shortcuts; actual Android actions, availability, exported activity/permissions and authentication remain unverified. Inspect source if available and corroborate with authorized K5 firmware evidence, including newer firmware when available. Do not guess or bypass restrictions.
- Next: identify supported entry points and verify HMG-API manifest capabilities and icon generation, then implement independent package, tests, signed internal build and parked vehicle validation. Verify install/removal and graceful handling of unavailable menus. No public RCs; stable 1.0.0 only after verification.
- Before each development commit read this handoff and current source; update handoff in the same commit. Keep detailed private evidence in Carplay-and-Kia-Research, never publish proprietary firmware or sensitive data. Source state authoritative. No companion repo runtime edits.

## Validation
Initial documentation only; no build, CI, device tests, or release. Repository was empty before initialization. Signing and SDK pin not yet configured.

# Signing workflow registration — 2026-11-30

Default branch contains only a fail-closed workflow registration so GitHub Actions can discover the manually dispatched workflow on development branch 1.0. It never reads signing secrets, builds or publishes. Select 1.0 for actual candidate signing; see that branch's SIGNING_HANDOFF.md. Historical runtime and published refs unchanged. No key access. This deliberately limited main-branch change is for workflow discoverability only.
