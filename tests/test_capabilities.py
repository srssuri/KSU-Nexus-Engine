from nexus_engine.capabilities import host_report


def test_host_report_does_not_claim_android_support():
    report = host_report().as_dict()
    assert report["properties"]["environment"] == "host"
    assert report["capabilities"][0]["available"] is False
