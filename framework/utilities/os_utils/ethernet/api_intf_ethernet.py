from .ethernet_linux import EthernetLinux
from .ethernet_win import EthernetWin

class EthernetAPI:
    def __init__(self, platform_obj):
        os_type = platform_obj.get_os_type()
        if os_type == "linux":
            self.ethernet = EthernetLinux()
        elif os_type == "windows":
            self.ethernet = EthernetWin()
        else:
            raise ValueError(f"Unsupported OS type: {os_type}")
