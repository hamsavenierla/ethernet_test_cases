from core.logger import setup_logger
from .ethernet_base import EthernetBase

class EthernetLinux(EthernetBase):
    def __init__(self, platform_obj):
        super().__init__()   # ✅ no arguments
        self.platform = platform_obj
        self.logger = setup_logger(self.__class__.__name__)

    def detect_device(self):
        try:
            output, error, exit_status = self.platform.exec_cmd("ip link show", "ssh")
            if exit_status != 0 or "eth" not in output:
                self.logger.error(f"No Ethernet device found. Error: {error}")
                return "", error, exit_status
            return output.strip(), error, exit_status
        except Exception as e:
            self.logger.error(f"Device detection failed: {str(e)}", exc_info=True)
            return "", str(e), -1

    def check_link_status(self):
        try:
            output, error, exit_status = self.platform.exec_cmd("dmesg | grep -i eth", "ssh")
            if exit_status == 0 and output.strip():
                out = output.lower()
                if "up" in out:
                    return "up", error, exit_status
                elif "down" in out:
                    return "down", error, exit_status
                else:
                    self.logger.error("Could not determine link status from dmesg")
                    return "", error, exit_status
            else:
                self.logger.warning("dmesg not permitted, falling back to ip link show")
                fallback_out, fallback_err, fallback_status = self.platform.exec_cmd("ip link show", "ssh")
                if fallback_status == 0:
                    out = fallback_out.lower()
                    if "state up" in out:
                        return "up", fallback_err, fallback_status
                    elif "state down" in out:
                        return "down", fallback_err, fallback_status
                return "", fallback_err, fallback_status
        except Exception as e:
            self.logger.error(f"Link status check failed: {str(e)}", exc_info=True)
            return "", str(e), -1

    def test_connectivity(self):
        try:
            output, error, exit_status = self.platform.exec_cmd("traceroute google.com", "ssh")
            if exit_status != 0:
                self.logger.error(f"Connectivity test failed. Error: {error}")
                return "", error, exit_status
            return output.strip(), error, exit_status
        except Exception as e:
            self.logger.error(f"Connectivity test failed: {str(e)}", exc_info=True)
            return "", str(e), -1
