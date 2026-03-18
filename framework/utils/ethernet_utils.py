# framework/utils/ethernet_utils.py
import importlib

def _get_module(platform_obj):
    os_type = platform_obj.get_os_type().lower()
    if "windows" in os_type:
        return importlib.import_module("framework.utils.os_utils.windows.ethernet_utils")
    else:
        return importlib.import_module("framework.utils.os_utils.linux.ethernet_utils")

class EthernetUtil:
    @staticmethod
    def get_device_info(platform_obj):
        return _get_module(platform_obj).get_device_info(platform_obj)

    @staticmethod
    def get_link_status(platform_obj):
        return _get_module(platform_obj).get_link_status(platform_obj)

    @staticmethod
    def check_connectivity(platform_obj, host="google.com"):
        return _get_module(platform_obj).check_connectivity(platform_obj, host)
