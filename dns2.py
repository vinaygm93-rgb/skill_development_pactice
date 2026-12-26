import socket

domain = "chatgpt.com"
ip = socket.gethostbyname(domain)

print(domain,ip)