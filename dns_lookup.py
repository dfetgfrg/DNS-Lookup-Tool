import socket

domain = input("Enter domain: ")

try:
    ip = socket.gethostbyname(domain)
    print("\nDNS Lookup Result")
    print("-----------------")
    print(f"Domain : {domain}")
    print(f"IP Address : {ip}")
except socket.gaierror:
    print("Invalid domain or unable to resolve.")
