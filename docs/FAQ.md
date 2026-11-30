# FAQ and glossary

## Does root guarantee overclocking?
No. Root grants access; the active kernel and hardware determine which controls exist and whether they are safe.

## Is every Samsung/OnePlus/Xiaomi phone supported?
No. Support is recorded per model/build/kernel and per capability.

## Does the current module improve performance?
No. It is an inert packaging scaffold.

## Can add-ons run shell scripts?
Not in the initial design. Arbitrary code execution requires a reviewed sandbox and permission broker.

## Glossary

- **Adapter:** implementation that discovers or interfaces with a specific platform.
- **Capability:** evidence-backed statement that an interface or operation is available.
- **KernelSU:** Android root solution with a kernel-based implementation.
- **OEM:** original equipment manufacturer.
- **SoC:** system-on-chip, including CPU/GPU and related components.
- **sysfs:** Linux virtual filesystem exposing kernel/device attributes; writing to it can affect hardware behavior.
- **Rollback:** documented process to restore the previous state after a change.
