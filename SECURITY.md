# Security policy

Do not report vulnerabilities in public issues. Use GitHub's private vulnerability reporting for this repository if enabled, or contact the maintainers through a private channel listed in the repository profile.

## Scope

Security-sensitive areas include root execution, KernelSU module scripts, add-on loading, package management, device discovery, and any future IPC/API boundary.

## Rules

- Never ask users to paste access tokens, private keys, or passwords into issues or chat.
- Never execute add-on-provided shell commands by default.
- Treat device properties, sysfs values, package lists, and add-on metadata as untrusted input.
- Require explicit user consent for privileged changes.
- Keep thermal protections and Android security boundaries intact.
- Provide a rollback path for every persistent mutation.
