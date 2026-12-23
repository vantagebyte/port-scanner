import socket
from concurrent.futures import ThreadPoolExecutor


COMMON_PORTS = {
    22: 'SSH',
    53: 'DNS',
    80: 'HTTP',
    443: 'HTTPS',
    8000: 'Test server',
}


def get_code(host,port):
    with socket.socket() as s:
        s.settimeout(3)
        return s.connect_ex((host,port))  

def check_port(port):
    return port, get_code(host,port)
    
host = input('Target (press Enter for this computer): ')
if host == '':
    host = '127.0.0.1'
closed = 0
unsure = []
no_answer = 0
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


with ThreadPoolExecutor(max_workers=20) as pool:
    results = pool.map(check_port, range(start, end+1))
    for port, code in results:
        if code == 0:
            name = COMMON_PORTS.get(port, 'unknown')
            print(f'Port {port} is open ({name})')
        elif code == 61:
            closed += 1
        else: 
            unsure.append(port)
for port in unsure:
    code = get_code(host, port)
    if code == 0:
        name = COMMON_PORTS.get(port, 'unknown')
        print(f'Port {port} is open ({name})') 
    elif code == 61:
        closed += 1
    else:
        no_answer += 1
        
print(f'{closed} ports closed')
print(f'{no_answer} port gave no answer')