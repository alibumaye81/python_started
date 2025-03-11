with open("junos_sh_arp.txt") as f:
    output = f.read()

for line in output.splitlines():
    #print(line)
    if line.startswith("MAC") or line.startswith("Total"):
        continue
    mac_addy,ip_addy,_,_,_ = line.split()
    #print(mac_addy)
    mac_addy_new = mac_addy.split(":")
    mac_addy_new = "-".join(mac_addy_new)
    #print(mac_addy_new)
    print(f"MAC address to IP address mapping is  {mac_addy_new} ---> {ip_addy}")
