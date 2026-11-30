# Launcher contract and validation

Research checkpoint, not an installable mod. Candidate registration in launcher-candidate.json deliberately has no package metadata, hooks, executable code, privilege elevation or release workflow.

Verified HMG-API source at RC10 pin daa083717f07565ba16dc8a4d26291b7d68d3bf4 and inspected current main snapshot 539fcad32058e79f498d5f4d5236c875e4efcd03:
- core/runtime/java/hmgapi/hook/Mods.java reads provides.launcher, expands a leading dot class relative to package, accepts title and four icon variants.
- core/runtime/java/hmgapi/hook/HmgApi.java checks getActivityInfo and inserts the component into the stock launcher menu and editor; unavailable activities are skipped.
- getActivityInfo establishes existence, not authorization to launch. The launcher owns dispatch. Existing Nemesis implementation uses a privileged route; it is not evidence for ordinary stock launcher permissions.
- Distinct class names allow separate entries even with the same package, based on class-based lookup in framework source. No new HMG-API hook is justified yet.

## Parked validation gate
Inspect the OEM manifest for both activities and the actual launcher caller permissions. Verify direct supported launch, normal OEM authentication and restrictions, back navigation, both independent titles and icons, removal and absent-component behavior. If launch is denied, do not circumvent the permission or add a privileged fallback. Record the unsupported configuration and reevaluate supported options. No stock system files changed. No automatic startup or menu opening while driving. Only after permission/behavior verification finalize package metadata, license, icons and signed internal build.

## Firmware evidence request
Resolve the actual APK location for com.hkmc.system.app.engineering using ordinary package metadata; request the exact APK/ODEX and launcher evidence from Firmware Dumper. Do not guess filenames or include proprietary binaries in public repositories.

## Internal candidate assembly
The development branch builds a manifest-only, 260507 K5-scoped package with eight generated PNGs and disposable signer. No executable, no services, no stock modifications. The SDK floor is final 1.1.0; RC10 source pin used for build/contract comparison; actual installed manager acceptance must be checked. Only for parked validation on the target; no testing of unauthorized access. If either activity is denied or not subject to normal OEM restrictions, stop and remove candidate. Do not install disposable artifact over any permanently signed version. License and permanent signing remain pre-release decisions.

Owner-approved temporary NCPU signer permits normal parked testing before OEM manifest collection. No change to permission restrictions or launch design. See SIGNING_HANDOFF.md.
