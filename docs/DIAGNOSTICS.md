# Diagnostics and testing

## Diagnostic principles

Diagnostics should be read-only, bounded, privacy-aware, and reproducible. Prefer Android public APIs and documented kernel interfaces. Do not collect personal files or upload logs automatically.

## Suggested diagnostic record

- Model and product identifiers needed for compatibility (redact unique serials).
- Android release and build fingerprint.
- Kernel release and boot state.
- SoC family when reliably detected.
- Available CPU/GPU/devfreq interfaces.
- Thermal-zone names and readable values, without modifying policy.
- KernelSU presence/version when available.
- Probe timestamp and adapter version.

## Test levels

1. Unit tests for parsers, validators, and policy decisions.
2. Fixture tests for representative Android property and sysfs outputs.
3. Integration tests on emulators or disposable test devices.
4. Device tests on exact model/build/kernel combinations.
5. Recovery tests proving that failed operations can be reverted.

Host tests do not prove Android compatibility or safety on a physical device.
