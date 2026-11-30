# Compatibility strategy

## Important distinction

Brand-level compatibility is not meaningful on its own. Two phones from one OEM can use different SoCs, kernels, vendor partitions, firmware branches, and exposed interfaces. Compatibility must be recorded against a model, build fingerprint, Android release, kernel, and tested capability.

## OEM research targets

| Platform family | Research target | Notes |
|---|---|---|
| Samsung One UI | Planned | Exynos and Snapdragon variants differ |
| OnePlus OxygenOS | Planned | Version and device branch matter |
| OPPO ColorOS | Planned | Closely related branches still vary |
| realme UI | Planned | Validate per device |
| Xiaomi HyperOS / MIUI | Planned | Device and region branches vary |
| Google Pixel Android | Planned | AOSP-like baseline, Tensor-specific details |
| Nothing OS | Planned | Validate framework and kernel interfaces |
| Motorola Hello UI | Planned | Near-stock does not mean identical |
| Sony Xperia UI | Planned | Model-specific kernel interfaces |
| ASUS ZenUI / ROG UI | Planned | Gaming features may be proprietary |
| vivo Funtouch / OriginOS | Planned | Regional differences |
| HONOR MagicOS | Planned | Validate restrictions per release |
| Huawei EMUI / HarmonyOS | Conditional | Android compatibility varies by platform/version |
| Tecno HiOS / Infinix XOS | Planned | Validate per model |
| AOSP / LineageOS derivatives | Planned | ROM build and kernel remain decisive |

## SoC families

Qualcomm Snapdragon, Samsung Exynos, MediaTek Dimensity/Helio, Google Tensor, Unisoc, and generic ARM64 CPUFreq are research targets. No universal tuning recipe is assumed.

## Capability states

- `verified`: detected and tested on the exact target configuration.
- `detected`: interface exists, but behavior is not yet validated.
- `unsupported`: required interface is absent or incompatible.
- `unknown`: evidence is insufficient; feature stays unavailable.

## Evidence required for a support claim

Record device model, build fingerprint (redacted where appropriate), Android version, kernel version, boot state, adapter version, probe evidence, test date, test result, and rollback result. Never publish serial numbers, account IDs, or personal identifiers.

## Safety constraints

Never disable thermal protections. Never infer overclock support from root access. Do not write guessed values to sysfs or vendor nodes. A feature must be disabled when its interface or valid range cannot be established.
