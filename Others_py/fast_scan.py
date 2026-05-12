import asyncio
import time
import json
import argparse
from datetime import datetime

async def scan_port(host, port, semaphore, timeout):
    async with semaphore:
        try:
            conn = asyncio.open_connection(host, port)
            _, writer = await asyncio.wait_for(conn, timeout=timeout)
            writer.close()
            await writer.wait_closed()
            return port
        except:
            return None

def parse_ports(port_str):
    if "-" in port_str:
        start, end = map(int, port_str.split("-"))
        return list(range(start, end + 1))
    else:
        return [int(p) for p in port_str.split(",")]

async def main():
    parser = argparse.ArgumentParser(description="Escáner de puertos profesional")
    parser.add_argument("target", help="IP objetivo")
    parser.add_argument("--ports", default="1-1024", help="Rango o lista")
    parser.add_argument("--rate", type=int, default=200, help="Concurrencia")
    parser.add_argument("--timeout", type=float, default=0.5, help="Timeout")
    parser.add_argument("--output", help="Archivo JSON de salida")
    
    args = parser.parse_args()
    port_list = parse_ports(args.ports)
    sem = asyncio.Semaphore(args.rate)

    start_time = time.perf_counter()
    
    tasks = [scan_port(args.target, p, sem, args.timeout) for p in port_list]
    results = await asyncio.gather(*tasks)
    
    open_ports = sorted(p for p in results if p is not None)
    duration = time.perf_counter() - start_time

    output_data = {
        "target": args.target,
        "scan_time_seconds": round(duration, 1), 
        "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"), 
        "open_ports": open_ports
    }

    if args.output:
        with open(args.output, "w") as f:
            json.dump(output_data, f, indent=2)
    
    print(json.dumps(output_data, indent=2))

if __name__ == "__main__":
    asyncio.run(main())
