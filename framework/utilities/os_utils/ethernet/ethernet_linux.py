import subprocess
from core.logger import setup_logger
from .ethernet_base import EthernetBase

class EthernetLinux(EthernetBase):
    def __init__(self):
        self.logger = setup_logger(self.__class__.__name__)

    def detect_device(self):
        try:
            result = subprocess.run("ip link show", shell=True, capture_output=True, text=True)
            if result.returncode == 0 and "eth" in result.stdout:
                return result.stdout.strip()
            else:
                self.logger.error("No Ethernet device found")
                return ""
        except Exception as e:
            self.logger.error(f"Device detection failed: {e}")
            return ""

    def check_link_status(self):
        try:
            # Primary command: dmesg
            result = subprocess.run("dmesg | grep -i eth", shell=True, capture_output=True, text=True)
            if result.returncode == 0 and result.stdout.strip():
                output = result.stdout.strip().lower()
                if "up" in output:
                    return "up"
                elif "down" in output:
                    return "down"
                else:
                    self.logger.error("Could not determine link status from dmesg")
                    return ""
            else:
                # Fallback to ip link show if dmesg fails
                self.logger.warning("dmesg not permitted, falling back to ip link show")
                fallback = subprocess.run("ip link show", shell=True, capture_output=True, text=True)
                if fallback.returncode == 0:
                    out = fallback.stdout.strip().lower()
                    if "state up" in out:
                        return "up"
                    elif "state down" in out:
                        return "down"
                return ""
        except Exception as e:
            self.logger.error(f"Link status check failed: {e}")
            return ""

    def test_connectivity(self):
        try:
            result = subprocess.run("traceroute google.com", shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                self.logger.error(f"Connectivity test failed: {result.stderr.strip()}")
                return ""
        except Exception as e:
            self.logger.error(f"Connectivity test failed: {e}")
            return ""
