import socket
import time

def scan_port(host: str, port: int, timeout: float = 1.0) -> bool:
    """Intenta conectar a un puerto TCP específico."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        try:
            s.connect((host, port))
            return True
        except (socket.timeout, ConnectionRefusedError, OSError):
            return False

if __name__ == "__main__":
    # La IP de la máquina Meow en HTB
    host = "10.129.192.230" 
    print(f"Iniciando escaneo secuencial en {host} (HTB)...")
    
    start = time.perf_counter()
    
    open_ports = []
    for p in range(1, 1025):
        if scan_port(host, p):
            open_ports.append(p)
            print(f"[+] Puerto {p} abierto")
            
    elapsed = time.perf_counter() - start
    print(f"\n--- Resultados ---")
    print(f"Puertos abiertos en el rango 1-1025: {open_ports}")
    print(f"Tiempo total: {elapsed:.2f} segundos")
