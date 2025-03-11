with open("show_ip_int_brief.txt") as f:
    show_ip_int_brief = f.read()

#print(show_ip_int_brief)
ip_new = []
intf_new =[]
for line in show_ip_int_brief.splitlines():
    if "10" in line:
        #print(line.split())
        intf, ip_addr, _, _, _, _ = line.split()
        ip_new.append(f"{ip_addr}")
        intf_new.append(f"{intf}") 
                        
print("The ip addresses are=",ip_new)
print("The interfaces are=",intf_new)