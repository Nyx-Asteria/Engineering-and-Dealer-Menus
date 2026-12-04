# Engineering & Dealer Menus 1.0.0 — signing handoff

Branch 1.0, exact source commit containing this handoff; verify latest CI for it. Prior 4bfd087 CI 46511013260 passed. ID engineering-dealer-menus, HMG-API >=1.1.0, pinned RC10 build source daa083717f07565ba16dc8a4d26291b7d68d3bf4. DL322 USA firmware 260507 only. No APK, hooks, services, stock file modifications or dependencies.

## Signing
Set Actions MOD_KEY and MOD_KEY_PUB to outer-base64 encoding of matching NCPU key files; set repository variable NCPU_SIGNER_UUID from trusted public key using Signing uuid. Run Launcher candidate validation on 1.0 with signed_candidate=true. Default is disposable, not suitable for vehicle. Signed archive engineering-dealer-menus-1.0.0-SIGNED-INTERNAL.zip plus SHA256SUMS in menu-SIGNED-INTERNAL-<SHA>. Verify head SHA and checksums; put signed mod ZIP into HMGAPI/updates on USB for HMG-API Updates. No automatic publication.

## Changelog and validation
Two direct stock menu activities, eight stock-style placeholder icon variants, restricted K5 manifest, independent of Nemesis/Icon Packs. Nemesis source demonstrates existing unmodified OEM activities; its privileged launch method does not prove stock launcher access. Owner accepts direct manifest approach; parked acceptance test both entries, ordinary OEM authentication, normal back/home, unavailable or denied behavior, disable/remove and reboot; do not bypass access checks or vehicle restrictions. If denied, document and reassess normal supported access. No need to wait for separate dump before signing. Actual activity permission and vehicle behavior pending; no runtime code or signing key accessed. License choice before public publication (no imported third-party code).


Publisher source is now main. Existing signed artifact 15437595240 from run 46542354717 remains the exact original candidate. Promotion workflow verifies hashes and approved signing step, supplies license separately and renames outer ZIP without modifying bytes. Future release must maintain actual package/manifest compatibility. No public release authorized by this checkpoint.


Owner explicitly authorized public testing prerelease 1.0.0 despite pending parked validation. The existing permanent-signed artifact is the release source; no new signing required.
