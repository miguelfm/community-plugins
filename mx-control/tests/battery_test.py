# Regression tests for the Solaar 1.1.20 battery reading correction.
import sys
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))
import mxctl  # noqa: E402
from logitech_receiver import base  # noqa: E402
from logitech_receiver.common import Battery, BatteryStatus  # noqa: E402


def test_battery_status():
    for status in (BatteryStatus.DISCHARGING, BatteryStatus.RECHARGING, None):
        device = Mock()
        device.battery.return_value = Battery(95, None, status, None)
        payload = mxctl.battery_payload(device)
        assert payload["level"] == 95
        assert payload["status"] == (str(status) if status is not None else "")


def test_distinct_software_id():
    with patch.object(base, "SOLAAR_SOFTWARE_ID", 0x0B, create=True):
        modules, error = mxctl.import_solaar()
        assert not error
        assert modules["base"].SOLAAR_SOFTWARE_ID == 0x0C


if __name__ == "__main__":
    test_battery_status()
    test_distinct_software_id()
    print("ok")
