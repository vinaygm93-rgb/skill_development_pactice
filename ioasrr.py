import ipaddress

ip = input("enter an ip address")



try:
    address = ipaddress.ip_address(ip)

    print("Ip Address:", address)
    print("Version:",address.version)
    print("private:", address.is_private)
    print("LooBack:", address.is_loopback)
except ValueError:
    print("invaild ip")