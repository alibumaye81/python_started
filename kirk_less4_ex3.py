
with open("arubacx_show_vlan.txt") as f:
    arubacx_show_vlan = f.read()
    
vlans = []

for line in arubacx_show_vlan.splitlines():
    dict ={}
    if "-----" in line or "Name" in line:
        continue
    vlan_no,*_,intf_list = line.split()
    intf_lis = intf_list.split(",")
    int_grp = []
    for intf in intf_lis:
        
        if "-" in intf:
            start_intf, end_intf = intf.split("-")
            #print(start_intf)
            base_intf = start_intf[:-1]
            if "/" in start_intf:
                start_int = start_intf.split("/")
                start_idx = int(start_int[-1])
            if "/" in end_intf:
                end_int = end_intf.split("/")
                end_idx = int(end_int[-1])
            if "lag" in  start_intf and "lag" in end_intf:
                start_int = start_intf.split("lag")
                start_idx = int(start_int[-1])
                end_int = end_intf.split("lag")
                end_idx = int(end_int[-1])
            new_intf = [f"{base_intf}{x}" for x in range(start_idx, end_idx +1)]
            int_grp.extend(new_intf)
            #print(int_grp)
        else:
            int_grp.append(intf)
    dict[vlan_no] = int_grp

    print(dict)