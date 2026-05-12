import xml.etree.ElementTree as ET
import json

def parse_nmap_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    
    scan_results = []

    for host in root.findall('host'):
        address = host.find('address').get('addr')
        status = host.find('status').get('state')
        
        host_data = {
            "ip": address,
            "status": status,
            "ports": []
        }

        for port in host.findall('.//port'):
            port_id = port.get('portid')
            state = port.find('state').get('state')
            
            service = port.find('service')
            service_name = service.get('name') if service is not None else "unknown"
            service_product = service.get('product') if service is not None else ""
            service_version = service.get('version') if service is not None else ""

            if state == "open":
                host_data["ports"].append({
                    "port": int(port_id),
                    "service": service_name,
                    "product": service_product,
                    "version": service_version
                })
        
        scan_results.append(host_data)
    
    return scan_results

if __name__ == "__main__":
    archivo_xml = "localhost.xml"
    
    try:
        data = parse_nmap_xml(archivo_xml)
        print(json.dumps(data, indent=4))
        
        with open("nmap_report.json", "w") as f:
            json.dump(data, f, indent=4)
        print(f"\n[+] Reporte enriquecido guardado en nmap_report.json")
        
    except FileNotFoundError:
        print(f"[!] Error: No se encontró el archivo {archivo_xml}. ¿Corriste el comando nmap?")
