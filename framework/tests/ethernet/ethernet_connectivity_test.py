import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from framework.tests.base_test import BaseTest
from framework.utils.ethernet_utils import EthernetUtil

class EthernetConnectivityTest(BaseTest):
    def do_test(self):
        result = EthernetUtil.check_connectivity(self.platform_obj, "google.com")
        if result:
            print("PASS: Network connectivity verified")
            print(result)
            self.result.set_result(True, str(result))
        else:
            print("FAIL: Connectivity test failed")
            self.result.set_result(False, "No connectivity")

if __name__ == "__main__":
    test = EthernetConnectivityTest()
    test.run()
