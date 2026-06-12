
#!/usr/bin/env python3

import socket
import sys
import concurrent.futures

# Dictionary: Port Number -> Service Name
PORT_SERVICES = {
    21: 'FTP',    22: 'SSH',     23: 'Telnet', 25: 'SMTP',
    80: 'HTTP',  110: 'POP3',  143: 'IMAP',   443: 'HTTPS',
    445: 'SMB',   3306: 'MySQL', 3389: 'RDP',  8080: 'HTTP-Alt'
}

def scan_port(ip, port):
    """Check if one port is open"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)
    result = sock.connect_ex((ip, port))
    sock.close()
    return result == 0

def scan_all(ip, start_port, end_port):
    """Scan multiple ports"""
    print(f"[*] Scanning {ip} from port {start_port} to {end_port}...")
    
    open_ports = []
    
    # Scan ports using multiple threads (faster)
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
        ports_to_scan = range(start_port, end_port + 1)
        results = executor.map(lambda p: (p, scan_port(ip, p)), ports_to_scan)
        
        for port, is_open in results:
            if is_open:
                service = PORT_SERVICES.get(port, "unknown")
                print(f"[OPEN] Port {port} - {service}")
                open_ports.append(port)
    
    return open_ports

# Main Program
if __name__ == "__main__":
    print("=" * 40)
    print("  SIMPLE NETWORK SCANNER")
    print("  Like Nmap - For Learning")
    print("=" * 40)
    
    # Get target from user
    target = input("\nEnter target IP: ")
    start = int(input("Start port [1]: ") or "1")
    end = int(input("End port [100]: ") or "100")
    
    print()
    open_ports = scan_all(target, start, end)
    
    print("\n" + "=" * 40)
    print(f"Result: Found {len(open_ports)} open ports")
    print("=" * 40)

