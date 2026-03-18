from framework.platforms.beagle_platform import BeaglePlatform
from framework.platforms.windows_platform import WindowsPlatform
from framework.platforms.linux_platform import LinuxPlatform

class PlatformFactory:

    @staticmethod
    def create_platform(name):
        name = name.lower()

        if name == "beagle":
            return BeaglePlatform()
        elif name == "windows":
            return WindowsPlatform()
        elif name == "linux":
            return LinuxPlatform()
        else:
            raise ValueError(f"Unsupported platform: {name}")
