import subprocess

def run_command(cmd):
    try:
        result = subprocess.check_output(cmd, shell=True, text=True)
        return result.strip()
    except subprocess.CalledProcessError as e:
        return f"Error running command: {e}"

def get_device_info(platform_obj=None):
    # Modern PowerShell command instead of deprecated WMIC
    ps_command = 'powershell -Command "Get-NetAdapter | Format-Table -Property Name, InterfaceDescription, MacAddress, Status"'
    return run_command(ps_command)

def get_link_status(platform_obj=None):
    # Show adapter name and status
    ps_command = 'powershell -Command "Get-NetAdapter | Select-Object Name, Status"'
    return run_command(ps_command)

def check_connectivity(platform_obj=None, host="google.com"):
    # Use Test-Connection (PowerShell equivalent of ping/tracert)
    ps_command = f'powershell -Command "Test-Connection -ComputerName {host} -Count 2"'
    return run_command(ps_command)
