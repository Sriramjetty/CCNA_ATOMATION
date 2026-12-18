# LIST
routers = ["Router1", "Router2", "Router3"]

print("LIST")
print(routers)
print("Total Routers:", len(routers))


# TUPLE
device = ("Cisco", "Router", "192.168.1.1")

print("\nTUPLE")
print("Vendor:", device[0])
print("Device:", device[1])
print("IP Address:", device[2])


# SET
ip_addresses = {
    "192.168.1.1",
    "192.168.1.2",
    "192.168.1.1"
}

print("\nSET")
print(ip_addresses)


# DICTIONARY
router = {
    "hostname": "R1",
    "ip_address": "192.168.1.1",
    "vendor": "Cisco",
    "status": "Active"
}

print("\nDICTIONARY")
print("Hostname:", router["hostname"])
print("IP Address:", router["ip_address"])
print("Vendor:", router["vendor"])
print("Status:", router["status"])