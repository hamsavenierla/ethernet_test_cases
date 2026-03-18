import subprocess

def run_command(cmd):
    try:
        result = subprocess.check_output(cmd, shell=True, text=True)
        return result.strip()
    except subprocess.CalledProcessError as e:
        return f"Error running command: {e}"

def get_device_info(platform_obj=None):
    # Show all network interfaces
    return run_command("ip link show")

def get_link_status(platform_obj=None):
    # Show link status for eth0 (adjust interface name if needed)
    return run_command("ethtool eth0")

def check_connectivity(platform_obj=None, host="google.com"):
    # Simple connectivity check
    return run_command(f"ping -c 2 {host}")
