# Engineering & Dealer Menus

Direct access to the factory Engineering Menu and Dealer Menu from the Gen5W all-apps launcher, powered by [HMG-API](https://github.com/Open-HMG/HMG-API).

## Planned features

- Two separate launcher entries with their own stock-style icons.
- Launch the original OEM menus using supported Android entry points, preserving authentication and operating restrictions.
- Independent installation and removal; no changes to stock system files, no Icon Packs requirement, and no intended Nemesis runtime dependency.

## Development status

Initial 1.0.0 development on branch `1.0`. A manifest-only disposable-signed internal candidate is built by CI. Not a release and not a verified vehicle installation. First target is Kia K5 DL322 USA Gen5W_M; actual menu entry points and compatibility have not yet been verified. See [HANDOFF.md](HANDOFF.md) for the implementation plan and validation gates.

## References

- [HMG-API Nemesis Shortcut](https://github.com/Open-HMG/hmgapi-nemesis-shortcut): manifest-only launcher registration example.
- [Nemesis](https://github.com/xwtk/hmg_nemesis): existing OEM menu shortcuts are an investigation lead.

Independent project, not a fork. No upstream code or OEM assets imported at this stage.

## Internal signing
See [SIGNING_HANDOFF.md](SIGNING_HANDOFF.md) for explicit owner-controlled signing and parked validation. Ordinary CI is disposable; no public release.
