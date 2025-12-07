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

def show_cmd(telnet_conn, cmd='show ip int brief'):
    write(telnet_conn, cmd)
    data = read(telnet_conn)
    return data

if __name__ == '__main__':
    ip_addr = '192.168.122.253'
    username = 'TOPSY'
    password = getpass('Enter password: ')
    tn = Telnet(ip_addr)
    new_show = show_cmd(tn)

    
