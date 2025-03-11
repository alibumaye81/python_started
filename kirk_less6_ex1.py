from telnetlib import Telnet
import time
from getpass import getpass

def read(telnet_conn, sleep=1.5):
    time.sleep(sleep)
    return telnet_conn.read_very_eager().decode('utf-8')
    #return telnet_conn.read_until(b'Username:', timeout=1).decode('utf-8')

def write(telnet_conn, cmd):
    data = cmd.encode('utf-8') + b'\n'
    telnet_conn.write(data)




if __name__ == '__main__':
    ip_addr = '192.168.122.253'
    username = 'TOPSY'
    tn = Telnet(ip_addr)
    output = read(tn)
    print(output)

    if re.search('sername:', output):
        write(tn, username)
        output = read(tn)
        print(output)

    if re.search('assword', output):
        write(tn, getpass())
        output = read(tn)
        print(output)