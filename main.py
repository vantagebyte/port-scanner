import socket

COMMON_PORTS = {
    22: 'SSH',
    53: 'DNS',
    80: 'HTTP',
    443: 'HTTPS',
    8000: 'Test server',
}


def is_open(host,port):
    with socket.socket() as s:
        s.settimeout(1)
        result = s.connect_ex((host,port))
    return result == 0
    
host = input('Target (press Enter for this computer): ')
if host == '':
    host = '127.0.0.1'
closed = 0
while True:
    try:
        start = int(input('First port: '))
        end = int(input('Last port: '))
        if 1 <= start <= end <= 65535:
            break
        else:
            print('Ports must be 1 to 65535, lowest first')
    except ValueError:
        print('Please enter a whole number')



for port in range(start, end+1):
    if is_open(host,port):
        name = COMMON_PORTS.get(port, 'unknown')
        print(f'Port {port} is open ({name})')
    else:
        closed += 1 
    
print(f'{closed} ports closed')