# Passive KernelSU module scaffold

This module is intentionally inert. It does not tune CPU/GPU frequencies, alter thermal policy, debloat packages, change SELinux, or write to sysfs.

Do not install this scaffold expecting performance gains. It exists to establish packaging conventions for future reviewed integrations. Any future privileged feature must be opt-in, device-capability checked, logged, reversible, and tested on the exact target build.
