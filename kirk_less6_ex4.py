from telnetlib import Telnet
import time
from getpass import getpass

def login(telnet_conn, username, password):
    output = telnet_conn.read_until(b'Username:', timeout=1).decode('utf-8')
    telnet_conn.write(username.encode('utf-8') + b'\n')
    output += telnet_conn.read_until(b'Password:', timeout=1).decode('utf-8')
    telnet_conn.write(password.encode('utf-8') + b'\n')
    return output

if __name__ == '__main__':
    ip_addr = '192.168.122.253'
    username = 'TOPSY'
    password = getpass()
    tn = Telnet(ip_addr)
    if re.search('sername:', login(tn, username, password)):
        print('Login successful')
    else:
        print('Login failed')