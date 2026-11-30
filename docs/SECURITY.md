# Security model

## Threat model

The engine may run on rooted devices and therefore has access to powerful interfaces. Threats include malicious add-ons, malformed manifests, spoofed device properties, unsafe shell arguments, compromised update channels, and accidental destructive operations.

## Trust boundaries

- Core code is reviewed and versioned.
- Add-on metadata is untrusted input.
- Add-ons receive only declared capabilities.
- Privileged operations are brokered through a narrow API.
- Device probe output is evidence, not executable configuration.

## Permission model

The initial manifest recognizes only:
- `device.read`
- `diagnostics.read`
- `ui.extension`
- `profiles.read`

These permissions are declarations for future enforcement, not a claim that a complete sandbox already exists. No add-on is allowed to request arbitrary root shell access in this initial API.

## Required safeguards for future mutations

1. Explain the exact change and its impact.
2. Verify model/build/kernel prerequisites.
3. Capture current state when possible.
4. Require explicit confirmation.
5. Apply one bounded operation at a time.
6. Verify the result.
7. Provide rollback and audit output.

## Never implement

- Thermal-throttling bypasses.
- Silent persistent root actions.
- Blind sysfs writes.
- Arbitrary add-on shell execution.
- Security-feature disabling as a performance shortcut.
- Automatic package removal of critical system components.
