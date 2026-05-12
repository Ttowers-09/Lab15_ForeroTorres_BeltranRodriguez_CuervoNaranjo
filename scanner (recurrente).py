import socket
import time
from concurrent.futures import ThreadPoolExecutor

def scan_port(args: tuple[str, int]) -> int | None:
    host, port = args
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)  # Bajamos a 0.5 para mayor velocidad
        try:
            s.connect((host, port))
            return port
        except (socket.timeout, ConnectionRefusedError, OSError):
            return None

def run_scanner(host: str, port_range: range, workers: int):
    print(f"\n[+] Escaneando con {workers} hilos...")
    start = time.perf_counter()
    
    # Creamos el pool de hilos
    with ThreadPoolExecutor(max_workers=workers) as executor:
        scan_args = [(host, p) for p in port_range]
        results = executor.map(scan_port, scan_args)
    
    open_ports = sorted(p for p in results if p is not None)
    elapsed = time.perf_counter() - start
    
    print(f"Puertos abiertos: {open_ports}")
    print(f"Tiempo con {workers} hilos: {elapsed:.2f}s")
    return elapsed

if __name__ == "__main__":
    target_host = "10.129.192.230" # La IP de Meow
    ports = range(1, 1025) # El rango del laboratorio
    
    # El laboratorio pide probar con 50, 200 y 500 hilos
    tiempos = {}
    for w in [50, 200, 500]:
        t = run_scanner(target_host, ports, w)
        tiempos[w] = t

    print("\n--- RESUMEN DE RENDIMIENTO ---")
    print("Hilos | Tiempo")
    for w, t in tiempos.items():
        print(f"{w:5} | {t:.2f}s")
