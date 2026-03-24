from .ethernet_linux import EthernetLinux
from .ethernet_win import EthernetWindows   # ✅ match class name

class EthernetAPI:
    def __init__(self, platform_obj):
        os_type = platform_obj.get_os_type()
        if os_type == "linux":
            self.ethernet = EthernetLinux(platform_obj)   # ✅ pass platform_obj
        elif os_type == "windows":
            self.ethernet = EthernetWindows(platform_obj) # ✅ pass platform_obj
        else:
            raise ValueError(f"Unsupported OS type: {os_type}")
