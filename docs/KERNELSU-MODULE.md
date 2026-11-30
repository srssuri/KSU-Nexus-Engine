# KernelSU integration

## Current state

`module/` is a passive packaging scaffold. Its scripts only write a small informational log and exit. It makes no system changes.

## Future requirements

- Detect KernelSU version and supported module API.
- Keep module scripts minimal and auditable.
- Separate read-only discovery from privileged operations.
- Do not assume that KernelSU means every kernel node is writable.
- Make all persistent actions opt-in and reversible.
- Test install, update, disable, uninstall, and boot recovery.

## Installation warning

The scaffold is not a performance module and is not a recommendation to flash anything. Review the files before installing any future module build.
