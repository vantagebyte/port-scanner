import socket
from concurrent.futures import ThreadPoolExecutor


COMMON_PORTS = {
    22: 'SSH',
    53: 'DNS',
    80: 'HTTP',
    443: 'HTTPS',
    8000: 'Test server',
}

open_lines = []

def get_code(host,port):
    with socket.socket() as s:
        s.settimeout(3)
        return s.connect_ex((host,port))  

def check_port(port):
    return port, get_code(host,port)

def system_name(port):
    try:
        return socket.getservbyport(port, 'tcp')
    except OSError:
        return 'unknown'
    
def print_open(port):
    name = COMMON_PORTS.get(port, system_name(port))
    line = f'Port {port} is open ({name})'
    print(line)
    open_lines.append(line)

def main():       
    global host
    while True:
        host = input('Target (press Enter for this computer): ')
        if host == '':
            host = '127.0.0.1'
        try:
            socket.gethostbyname(host)
            address = socket.gethostbyname(host)
            print(f'Scanning {address}')
            break
        except socket.gaierror:
            print(f'Could not find {host}, check the spelling')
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
                print_open(port)
            elif code == 61:
                closed += 1
            else: 
                unsure.append(port)
    for port in unsure:
        code = get_code(host, port)
        if code == 0:
            print_open(port)
        elif code == 61:
            closed += 1
        else:
            no_answer += 1
            
    print(f'{closed} ports closed')
    word = 'port' if no_answer == 1 else 'ports'
    print(f'{no_answer} {word} gave no answer')
    with open('results.txt', 'w') as f:
        for line in open_lines:
            f.write(line + '\n')

if __name__ == '__main__':
    main()