import sys
import os
from pathlib import Path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Add project root BEFORE any framework imports
current = Path(__file__).resolve()

for parent in current.parents:
    if (parent / "framework").exists():
        sys.path.insert(0, str(parent))
        break

from framework.tests.base_test import BaseTest
from framework.core.testbed_utils import TestbedUtils
from framework.utilities.os_utils.api_intf_os_base import OSBaseAPI

class CpuDetectionTest(BaseTest):
    def pre_test(self):
        super().pre_test()
        self.logger.info("Executing pre-test for CpuDetectionTest")
        testbed_utils = TestbedUtils(self.user_input.args.config)
        self.expected_vendor = testbed_utils.get_value("expected_vendor")

    def do_test(self):
        self.logger.info("Running CPU Detection Test")
        cpu_obj = OSBaseAPI(self.platform_obj)
        output, error, exit_status = cpu_obj.cpu.get_cpu_vendor()
        
        self.logger.info(f"The actual vendor info: {output}")
        
        if exit_status == 0 and self.expected_vendor.lower() in output.lower():
            self.result.set_result(True, f"CPU correctly detected: {output}")
        else:
            self.result.set_result(False, f"CPU detection failed or vendor mismatch. Expected: {self.expected_vendor}, Got: {output}")
            
        return exit_status
            
if __name__ == "__main__":
    test = CpuDetectionTest()
    test.run()
