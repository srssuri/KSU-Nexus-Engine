# Operations, backups, and rollback

## Before changing a device

- Make a verified backup of important data.
- Know how to enter the device's recovery/download/bootloader mode.
- Keep the correct stock firmware and recovery tools available.
- Record the current build, kernel, and module list.
- Ensure adequate battery and a stable USB connection.

## Change lifecycle

1. Inspect and report.
2. Explain prerequisites and risk.
3. Preview exact values/packages/files affected.
4. Obtain explicit confirmation.
5. Apply a single bounded change.
6. Verify expected behavior.
7. Save rollback instructions and logs.

## Debloating

Future debloat tooling must use a reviewed package catalogue, protect critical packages, explain dependencies, support per-user disable/uninstall where appropriate, and provide restoration guidance. Never blindly remove packages based on a generic OEM list.

## Performance tuning

Never disable thermal protections or write undocumented values. Validate ranges from the active kernel and driver. Prefer reversible profiles and conservative defaults. Root access does not create hardware support that the kernel lacks.

## Recovery

If a change causes instability, use the documented rollback method for that exact feature. If Android cannot boot, use the device manufacturer's recovery process and restore known-good firmware/data as appropriate.
