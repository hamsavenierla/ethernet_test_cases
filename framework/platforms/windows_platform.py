import platform
import subprocess

class WindowsPlatform:
    def __init__(self):
        self.interfaces = {}

    def add_test_interface(self, interface_obj, intf_type):
        self.interfaces[intf_type] = interface_obj

    def connect_test_interface(self):
        for intf_type, intf_obj in self.interfaces.items():
            intf_obj.connect()

    def run_command(self, command):
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout.strip()

    def detect_os(self):
        return platform.system(), platform.release()

    def get_os_type(self):
        return "windows"

    def close(self):
        """Clean up interfaces or connections."""
        for intf_type, intf_obj in self.interfaces.items():
            if hasattr(intf_obj, "disconnect"):
                intf_obj.disconnect()
        self.interfaces.clear()
