import socket



def is_open(host,port):
    with socket.socket() as s:
        s.settimeout(1)
        result = s.connect_ex((host,port))
    return result == 0
    
host = '127.0.0.1'

closed = 0

for port in range(7990, 8011):
    if is_open(host,port):
        print(f'Port {port} is open')
    else:
        closed += 1 
    
print(f'{closed} ports closed')