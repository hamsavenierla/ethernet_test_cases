import argparse
import json
import sys
import os
import re
from pathlib import Path

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from platforms.platform_factory import PlatformFactory
from interfaces.interface_factory import InterfaceFactory

class ParseUserInput:
    def __init__(self):
        self.args = self._parse_arguments()
        self.user_input = self.parse_user_input(self.args.config)
        self.test_filter = getattr(self.args, "test", None)
        self.test_files = self._collect_test_files()

    def parse_user_input(self, config_file):
        with open(config_file) as f:
            self.user_input = json.load(f)
        return self.user_input

    def __create_platform_obj(self):
        platform_name = self.user_input.get("SUT", [{}])[0].get("platform", None)
        platform_obj = PlatformFactory.create_platform(platform_name)
        return platform_obj
        
    def create_dev_obj(self):
        self.platform_obj = self.__create_platform_obj()
        interfaces = self.user_input.get("SUT", [{}])[0].get("interfaces", [])
        for intf_cfg in interfaces:
            interface_obj = InterfaceFactory.create_test_intf(intf_cfg)
            self.platform_obj.add_test_interface(interface_obj, intf_cfg.get("type"))
        self.platform_obj.connect_test_interface()
    
    def _parse_arguments(self):
        parser = argparse.ArgumentParser(description="Test Runner CLI")
        parser.add_argument("--config", required=True, help="Path to configuration JSON file")
        parser.add_argument("--test", required=False, help="Optional test module/class to run (e.g. tests.ethernet)")
        return parser.parse_args()

    def _collect_test_files(self):
        """Map JSON test names to actual test files"""
        tests = self.user_input.get("tests", {})
        test_files = []
        # Correct base_dir: point to framework/tests
        base_dir = Path(__file__).parent.parent / "tests"

        for test_name in tests.keys():
            file_name = re.sub(r'([A-Z])', r'_\1', test_name).lower().strip("_")
            if "ethernet" in file_name:
                path = base_dir / "ethernet" / f"{file_name}.py"
            elif "cpu" in file_name:
                path = base_dir / "cpu" / f"{file_name}.py"
            else:
                continue

            if path.exists():
                test_files.append(path)
            else:
                print(f"Expected test file not found: {path}")

        return test_files

    def get_test_metadata(self):
        """Return module path and class name for each test file"""
        metadata = []
        # FIX: relative to project root, not just parent.parent
        project_root = Path(__file__).parent.parent.parent
        for path in self.test_files:
            rel_path = path.relative_to(project_root)
            module_path = ".".join(rel_path.with_suffix("").parts)
            for test_name in self.user_input.get("tests", {}).keys():
                if test_name.lower() in path.stem.lower():
                    metadata.append({"module_path": module_path, "class_name": test_name})
        return metadata

    def get_platform_obj(self):
        return self.platform_obj
    
    def parse_int_output(self, output):
        if isinstance(output, int):
            return output
        if not isinstance(output, str):
            raise ValueError(f"Unexpected type: {type(output)}")
        match = re.search(r'\d+', output)
        if not match:
            raise ValueError(f"No integer found in output: {output!r}")
        return int(match.group())
