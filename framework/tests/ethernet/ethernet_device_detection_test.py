import sys, os
from pathlib import Path

# Ensure project root is on sys.path
current = Path(__file__).resolve()
for parent in current.parents:
    if (parent / "framework").exists():
        sys.path.insert(0, str(parent))
        break

# from tests.base_test import BaseTest
from framework.tests.base_test import BaseTest
from framework.utilities.os_utils.ethernet.api_intf_ethernet import EthernetAPI

class EthernetDeviceDetectionTest(BaseTest):
    def do_test(self):
        self.logger.info("Running Ethernet Device Detection Test")
        eth_obj = EthernetAPI(self.platform_obj)
        try:
            output = eth_obj.ethernet.detect_device()
            if output:
                self.result.set_result(True, "Ethernet device detected")
                self.logger.info(f"Output: {output}")
            else:
                self.result.set_result(False, "No Ethernet device found")
                self.logger.error("Device detection failed")
        except Exception as e:
            self.result.set_result(False, str(e))
            self.logger.error(f"Exception in device detection: {e}")
        return 0

if __name__ == "__main__":
    test = EthernetDeviceDetectionTest()
    test.run()
