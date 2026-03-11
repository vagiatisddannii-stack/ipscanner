# Heres is the code copy paste it
import socket

print ("__IP SCANNER__")
ip = input("Type the domain: ")

def get_ip(target):
    try:
        ip = socket.gethostbyname(target)
        print (f"[+] IP found")
        print (f"[+] The domains IP is {ip}")
    except socket.gaierror:
        print (f"[-] Could not found domains ip - check if you add .com at the domai")
    except Extensions as e:
        print (f"[-] there was an error {e}")
get_ip(ip)
