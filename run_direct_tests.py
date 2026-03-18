import sys
import os
import argparse

# Ensure the framework folder is in the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from framework.tests.ethernet.ethernet_device_detection_test import EthernetDeviceDetectionTest
from framework.tests.ethernet.ethernet_link_status_test import EthernetLinkStatusTest
from framework.tests.ethernet.ethernet_connectivity_test import EthernetConnectivityTest

# Map test names to classes
TEST_MAP = {
    "EthernetDeviceDetectionTest": EthernetDeviceDetectionTest,
    "EthernetLinkStatusTest": EthernetLinkStatusTest,
    "EthernetConnectivityTest": EthernetConnectivityTest,
}

def run_tests(selected_test=None):
    if selected_test:
        # Run a single test by name
        if selected_test in TEST_MAP:
            print(f">> Running {selected_test}")
            TEST_MAP[selected_test]().run()
        else:
            print(f"Unknown test: {selected_test}")
    else:
        # Run all three tests
        print(">> Running EthernetDeviceDetectionTest")
        EthernetDeviceDetectionTest().run()

        print(">> Running EthernetLinkStatusTest")
        EthernetLinkStatusTest().run()

        print(">> Running EthernetConnectivityTest")
        EthernetConnectivityTest().run()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, help="Path to testbed config JSON")
    parser.add_argument("--test", help="Run a single test by name")
    args = parser.parse_args()

    # Inject the config into sys.argv so user_input_parser can pick it up
    sys.argv = [sys.argv[0], "--config", args.config]

    run_tests(args.test)
