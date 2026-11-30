# KSU Nexus Engine

**A capability-driven Android customization and diagnostics platform.**

KSU Nexus Engine is an extensible, safety-first project for Android devices using KernelSU or compatible environments. Its design separates device discovery, diagnostics, user-facing profiles, and optional add-ons. It does not assume that devices from the same manufacturer expose identical kernel interfaces.

> **Project status:** early development. Host-side tooling and documentation are the first milestone. Android UI, device adapters, and privileged integrations require separate implementation and device testing.

## Principles

- **Discover before changing:** inspect the actual device, ROM, kernel, and exposed interfaces.
- **Capability-based compatibility:** enable features only when the required interface is detected and validated.
- **Safe by default:** no thermal-limit bypasses, undocumented voltage writes, blind sysfs writes, or automatic debloating.
- **Reversible operations:** changes must have explicit previews, confirmation, and rollback plans.
- **Add-on boundaries:** optional features are independently versioned and permission-declared.
- **Open development:** GPL-3.0-or-later core; see `LICENSE`.

## Supported development host

Python 3.10+ and Git. The initial CLI runs on desktop hosts for manifest validation and project checks. Android-specific functionality is not implied by host-side success.

## Quick start

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

python -m pip install -e ".[dev]"
nexus --help
nexus inspect
nexus addon validate addons/example-addon/manifest.json
pytest
```

## Repository map

- `src/nexus_engine/` — host-side core and CLI
- `schemas/` — versioned add-on manifest schema
- `addons/` — example declarative add-on
- `module/` — passive KernelSU module scaffold
- `docs/` — project wiki and contributor documentation
- `tests/` — automated host-side tests

## Compatibility strategy

Targets include Samsung One UI, OnePlus OxygenOS, OPPO ColorOS, realme UI, Xiaomi HyperOS/MIUI, Pixel Android, Nothing OS, Motorola Hello UI, Sony Xperia UI, ASUS ZenUI/ROG UI, vivo Funtouch/OriginOS, HONOR MagicOS, Huawei EMUI/HarmonyOS (conditional), Tecno HiOS, Infinix XOS, and AOSP/LineageOS-derived ROMs.

These are **research targets, not blanket compatibility claims**. A feature is supported only when its required capability is detected on the exact model/build/kernel combination and covered by tests. See [the compatibility guide](docs/COMPATIBILITY.md).

## Safety notice

Root access is powerful. This project is not a guarantee against bootloops, data loss, overheating, or hardware damage. Keep backups, understand each operation, and do not apply tuning values copied from another device. Thermal protections must remain enabled.

## Documentation

Start with the [Wiki index](docs/README.md), then read [Architecture](docs/ARCHITECTURE.md), [Security model](docs/SECURITY.md), [Compatibility](docs/COMPATIBILITY.md), and [Add-on development](docs/ADDONS.md).

## License

The core is licensed under GNU GPL version 3 or later. Add-ons distributed independently may use their own compatible license; combined or derivative works require a case-by-case license review. See `LICENSE`.
