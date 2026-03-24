from core.logger import setup_logger
from .ethernet_base import EthernetBase

class EthernetWindows(EthernetBase):
    def __init__(self, platform_obj):
        super().__init__()   # ✅ no arguments
        self.platform = platform_obj
        self.logger = setup_logger(self.__class__.__name__)

    def detect_device(self):
        try:
            cmd = "wmic nic get Name, NetConnectionID, AdapterType, MACAddress"
            output, error, exit_status = self.platform.exec_cmd(cmd, "ssh")
            if exit_status != 0 or "Ethernet" not in output:
                self.logger.error(f"No Ethernet device found. Error: {error}")
                return "", error, exit_status
            return output.strip(), error, exit_status
        except Exception as e:
            self.logger.error(f"Device detection failed: {str(e)}", exc_info=True)
            return "", str(e), -1

    def check_link_status(self):
        try:
            cmd = "netsh interface show interface"
            output, error, exit_status = self.platform.exec_cmd(cmd, "ssh")
            if exit_status == 0 and output.strip():
                out = output.lower()
                if "connected" in out:
                    return "up", error, exit_status
                elif "disconnected" in out:
                    return "down", error, exit_status
                else:
                    self.logger.error("Could not determine link status from netsh output")
                    return "", error, exit_status
            else:
                self.logger.error(f"Link status command failed. Error: {error}")
                return "", error, exit_status
        except Exception as e:
            self.logger.error(f"Link status check failed: {str(e)}", exc_info=True)
            return "", str(e), -1

    def test_connectivity(self):
        try:
            cmd = "tracert google.com"
            output, error, exit_status = self.platform.exec_cmd(cmd, "ssh")
            if exit_status != 0:
                self.logger.error(f"Connectivity test failed. Error: {error}")
                return "", error, exit_status
            return output.strip(), error, exit_status
        except Exception as e:
            self.logger.error(f"Connectivity test failed: {str(e)}", exc_info=True)
            return "", str(e), -1
