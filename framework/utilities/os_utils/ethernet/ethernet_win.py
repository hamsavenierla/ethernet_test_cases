import subprocess
from core.logger import setup_logger
from .ethernet_base import EthernetBase

class EthernetWin(EthernetBase):
    def __init__(self):
        self.logger = setup_logger(self.__class__.__name__)

    def detect_device(self):
        try:
            result = subprocess.run("ipconfig /all", shell=True, capture_output=True, text=True)
            if result.returncode == 0 and "Ethernet" in result.stdout:
                return result.stdout.strip()
            else:
                self.logger.error("No Ethernet device found")
                return ""
        except Exception as e:
            self.logger.error(f"Device detection failed: {e}")
            return ""

    def check_link_status(self):
        try:
            result = subprocess.run("netsh interface show interface", shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                output = result.stdout.strip().lower()
                if "connected" in output:
                    return "up"
                elif "disconnected" in output:
                    return "down"
                else:
                    self.logger.error("Could not determine link status from netsh")
                    return ""
            else:
                self.logger.error(f"Link status command failed: {result.stderr.strip()}")
                return ""
        except Exception as e:
            self.logger.error(f"Link status check failed: {e}")
            return ""

    def test_connectivity(self):
        try:
            result = subprocess.run("tracert google.com", shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                self.logger.error(f"Connectivity test failed: {result.stderr.strip()}")
                return ""
        except Exception as e:
            self.logger.error(f"Connectivity test failed: {e}")
            return ""
