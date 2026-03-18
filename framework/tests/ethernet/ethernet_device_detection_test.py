import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from framework.tests.base_test import BaseTest
from framework.utils.ethernet_utils import EthernetUtil

class EthernetDeviceDetectionTest(BaseTest):
    def do_test(self):
        devices = EthernetUtil.get_device_info(self.platform_obj)
        if devices:
            print("PASS: Ethernet device detected")
            print(devices)
            self.result.set_result(True, str(devices))
        else:
            print("FAIL: No Ethernet devices detected")
            self.result.set_result(False, "No devices found")

if __name__ == "__main__":
    test = EthernetDeviceDetectionTest()
    test.run()
