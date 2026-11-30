"""Read-only capability primitives. Device-specific probes belong in adapters."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Capability:
    name: str
    available: bool
    evidence: str
    risk: str = "read-only"


@dataclass
class DeviceReport:
    properties: dict[str, str] = field(default_factory=dict)
    capabilities: list[Capability] = field(default_factory=list)

    def add(self, capability: Capability) -> None:
        self.capabilities.append(capability)

    def as_dict(self) -> dict:
        return {
            "properties": dict(sorted(self.properties.items())),
            "capabilities": [
                {
                    "name": item.name,
                    "available": item.available,
                    "evidence": item.evidence,
                    "risk": item.risk,
                }
                for item in sorted(self.capabilities, key=lambda x: x.name)
            ],
        }


def host_report() -> DeviceReport:
    """Return a clearly-labelled host report; never pretend this is Android detection."""
    report = DeviceReport(properties={"environment": "host"})
    report.add(Capability(
        name="android_device_probe",
        available=False,
        evidence="Host CLI: Android device adapter not connected",
    ))
    return report
