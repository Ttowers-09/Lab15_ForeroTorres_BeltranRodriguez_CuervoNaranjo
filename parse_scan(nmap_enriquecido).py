import xml.etree.ElementTree as ET
import json
import subprocess
import argparse

def get_ssh_key_type(ip):
    """Ejecuta ssh-keyscan y extrae el tipo de llave (Punto C)."""
    try:
        process = subprocess.run(
            ["ssh-keyscan", "-t", "ecdsa,ed25519", ip],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if process.stdout:
            for line in process.stdout.splitlines():
                if not line.startswith("#") and len(line.split()) > 1:
                    return line.split()[1]
        
        return "unknown"
    except subprocess.TimeoutExpired:
        return "timeout"
    except Exception:
        return "error"

def main():
    parser = argparse.ArgumentParser(description="Enriquecedor de Nmap")
    parser.add_argument("--input", required=True, help="Archivo XML de entrada")
    parser.add_argument("--output", required=True, help="Archivo JSON de salida")
    args = parser.parse_args()

    tree = ET.parse(args.input)
    root = tree.getroot()
    hosts_list = []

    for host in root.findall('host'):
        addr = host.find('address').get('addr')
        
        host_dict = {
            "ip": addr,
            "ports": []
        }

        has_ssh = False
        for port in host.findall('.//port'):
            p_id = int(port.get('portid'))
            state = port.find('state').get('state')
            
            if state == "open":
                host_dict["ports"].append(p_id)
                if p_id == 22:
                    has_ssh = True

        if has_ssh:
            print(f"[*] Puerto 22 detectado en {addr}. Obteniendo tipo de llave...")
            host_dict["ssh_host_key_type"] = get_ssh_key_type(addr)
        
        hosts_list.append(host_dict)

    with open(args.output, 'w') as f:
        json.dump(hosts_list, f, indent=4)
    
    print(f"[+] Archivo enriquecido guardado en: {args.output}")

if __name__ == "__main__":
    main()
