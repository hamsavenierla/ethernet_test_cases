import sys
import os
import importlib

# Ensure project root (the folder containing 'framework' and 'userinput') is on sys.path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

from framework.core.user_input_parser import ParseUserInput
from framework.core.test_engine import TestEngine

def run_tests(user_input):
    print("Loaded Config:")
    print(user_input.user_input)

    print("\nTest Files:")
    for test in user_input.test_files:
        print(" -", test)

    metadata = user_input.get_test_metadata()
    for item in metadata:
        module_path = item["module_path"]
        class_name = item["class_name"]

        print(f"\nRunning {class_name} from {module_path}")
        try:
            module = importlib.import_module(module_path)
            test_class = getattr(module, class_name)
            test = test_class()
            test.run()
        except Exception as e:
            print(f"Error running {class_name}: {e}")

if __name__ == "__main__":
    # Parse CLI arguments and config
    user_input = ParseUserInput()
    # Initialize engine (optional, for logging/setup)
    engine = TestEngine()
    # Run all tests listed in JSON
    run_tests(user_input)
