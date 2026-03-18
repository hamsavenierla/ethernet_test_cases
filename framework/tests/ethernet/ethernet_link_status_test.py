import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from framework.tests.base_test import BaseTest
from framework.utils.ethernet_utils import EthernetUtil

class EthernetLinkStatusTest(BaseTest):
    def do_test(self):
        status = EthernetUtil.get_link_status(self.platform_obj)
        if status:
            print("PASS: Link status retrieved")
            print(status)
            self.result.set_result(True, str(status))
        else:
            print("FAIL: No link status found")
            self.result.set_result(False, "No link status")

if __name__ == "__main__":
    test = EthernetLinkStatusTest()
    test.run()
