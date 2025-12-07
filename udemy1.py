from netmiko import ConnectHandler
from getpass import getpass
ios_l2_s2 = {
    "device_type": "cisco_ios"
    , "host": "192.168.122.253"
    "username": "TOPSY"
    , "password": getpass()
}
ios_l2_r2 = {
    "device_type": "cisco_ios"
    , "host": "192.168.122.179"
    "username": "TOPSY"
    , "password": getpass()
}

devices = [ios_l2_s2, ios_l2_r2]
for device in devices:
    net_connect = ConnectHandler(**device)
    print(net_connect.find_prompt())
    net_connect.disconnect()
for device in devices:
    net_connect = ConnectHandler(**device)
    for n in range(2, 11):
        print(f"Creating VLAN {n}")
        config_commands = [f'vlan {n}', f'name Python_VLAN_{n}']
        output = net_connect.send_config_set(config_commands)
        print(output)
