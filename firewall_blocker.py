
import subprocess

def block_ip(ip):
    command = f'netsh advfirewall firewall add rule name="Block_{ip}" dir=in action=block remoteip={ip}'
    subprocess.run(command, shell=True)
