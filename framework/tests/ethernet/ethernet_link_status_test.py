import sys, os
from pathlib import Path

# Ensure project root is on sys.path
current = Path(__file__).resolve()
for parent in current.parents:
    if (parent / "framework").exists():
        sys.path.insert(0, str(parent))
        break

from framework.tests.base_test import BaseTest
from framework.utilities.os_utils.ethernet.api_intf_ethernet import EthernetAPI

class EthernetLinkStatusTest(BaseTest):
    def do_test(self):
        self.logger.info("Running Ethernet Link Status Test")
        eth_obj = EthernetAPI(self.platform_obj)
        try:
            output, error, status = eth_obj.ethernet.check_link_status()   # ✅ unpack tuple
            if output and "up" in output.lower():
                self.result.set_result(True, "Link is up")
                self.logger.info(f"Output: {output}")
            else:
                self.result.set_result(False, "Link is down or not found")
                self.logger.error(f"Link status failed. Error: {error}")
        except Exception as e:
            self.result.set_result(False, str(e))
            self.logger.error(f"Exception in link status: {e}")
        return status   # ✅ return actual exit_status

if __name__ == "__main__":
    test = EthernetLinkStatusTest()
    test.run()
