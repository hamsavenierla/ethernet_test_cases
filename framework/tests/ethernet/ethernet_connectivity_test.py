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

class EthernetConnectivityTest(BaseTest):
    def do_test(self):
        self.logger.info("Running Ethernet Connectivity Test")
        eth_obj = EthernetAPI(self.platform_obj)
        try:
            output = eth_obj.ethernet.test_connectivity()
            if output:
                self.result.set_result(True, "Connectivity successful")
                self.logger.info(f"Output: {output}")
            else:
                self.result.set_result(False, "Connectivity failed")
                self.logger.error("Connectivity test failed")
        except Exception as e:
            self.result.set_result(False, str(e))
            self.logger.error(f"Exception in connectivity test: {e}")
        return 0

if __name__ == "__main__":
    test = EthernetConnectivityTest()
    test.run()
