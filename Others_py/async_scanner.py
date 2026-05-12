import asyncio
import time

async def scan_port(host: str, port: int, semaphore: asyncio.Semaphore) -> int | None:
    async with semaphore:
        try:
            conn = asyncio.open_connection(host, port)
            reader, writer = await asyncio.wait_for(conn, timeout=1.5)
            writer.close()
            await writer.wait_closed()
            return port
        except (asyncio.TimeoutError, ConnectionRefusedError, OSError):
            return None

async def main():
    target = "10.129.192.230"
    ports = range(1, 65535)
    limit = 200
    sem = asyncio.Semaphore(limit)

    print(f"[+] Iniciando escaneo ASÍNCRONO en {target} con límite de {limit}...")
    start = time.perf_counter()

    tasks = [scan_port(target, p, sem) for p in ports]
    results = await asyncio.gather(*tasks)

    open_ports = sorted(p for p in results if p is not None)
    elapsed = time.perf_counter() - start

    print(f"Puertos abiertos: {open_ports}")
    print(f"Tiempo asíncrono: {elapsed:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
