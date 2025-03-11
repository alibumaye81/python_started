from getpass import getpass
import re
from telnetlib import Telnet
import time

def read(telnet_conn, sleep=1.5):
    time.sleep(sleep)
    return telnet_conn.read_very_eager().decode('utf-8')
    #return telnet_conn.read_until(b'Username:', timeout=1).decode('utf-8')

def write(telnet_conn, cmd):
    data = cmd.encode('utf-8') + b'\n'
    telnet_conn.write(data)

def login(telnet_conn, username, password):
    debug = True
    prompt_term = r"#"
    data = read(telnet_conn)
    out_new = data
    if re.search('sername:', data):
        write(telnet_conn, username)
        data = read(telnet_conn)
        out_new += data
    if re.search('assword', data):
        write(telnet_conn, password)
        data = read(telnet_conn)
        out_new += data

    if debug:
        print(out_new)
    if re.search(prompt_term, data):
        return True
    else;
        return False
    
if __name__ == '__main__':
    ip_addr = '192.168.122.253'
    username = 'TOPSY'
    password = getpass('Enter password: ')
    tn = Telnet(ip_addr)
    new-status = login(tn, username, password)
    print(f"Login status: {new-status}")
# Compare this snippet from kirk_less6_ex4.py:


