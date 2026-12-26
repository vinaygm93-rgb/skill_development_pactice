import socket

domain = input("Enter: ")


try:
    ip_address = socket.gethostbyname(domain)

    print("Domain:", domain)
    print("ip address:", ip_address)

except socket.gaierror:
    print("DNS lookuo failed")