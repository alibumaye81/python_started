base_addr ="192.1."
output = {f"{base_addr}{x}.{y}"for x in range(5) for y in range(1,5) if x==y}
#print(output)


my_dict = {'device_type': 'cisco_ios', 'password': 'hyaundai_234!', 'username': 'TOPSY'}
#my_dict.update[my_dict]
#print.update


datacentre = [['equinix', 'telehouse'], ['mainone', 'rackcentre']]
dc1 = datacentre.copy()
print(id(dc1[0]))
print(id(datacentre[0]))

dc1[0].extend(["1.1.1.1"])
print(dc1)
print(datacentre)
