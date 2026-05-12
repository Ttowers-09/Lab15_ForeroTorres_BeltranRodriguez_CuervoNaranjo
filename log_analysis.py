import re
import numpy as np
from collections import Counter

def analyze_web():
    patterns = {
        "SQL Injection": r"(UNION SELECT|SELECT.*FROM|INSERT INTO)",
        "Path Traversal": r"(\.\.\/|\/etc\/passwd|\/windows\/win\.ini)",
        "XSS": r"(<script>|alert\(|onload=)",
        "Command Injection": r"(cmd=|id|whoami|cat\s+)"
    }
    
    attack_matches = []
    ips = []
    status_codes = []
    hourly_counts = Counter()

    with open("access.log", "r") as f:
        for line in f:
            time_match = re.search(r":(\d{2}):\d{2}:\d{2}", line)
            if time_match:
                hour = time_match.group(1)
                hourly_counts[hour] += 1
            
            parts = line.split()
            if len(parts) < 9: continue
            
            ip = parts[0]
            path = parts[6]
            status = parts[8]
            
            ips.append(ip)
            status_codes.append(status)

            for name, pattern in patterns.items():
                if re.search(pattern, path, re.IGNORECASE):
                    attack_matches.append((name, line.strip()))

    print("\n" + "="*20 + " RESULTADOS PUNTO C " + "="*20)
    print(f"\n[+] ATAQUES DETECTADOS:")
    for type, log in attack_matches[:10]: # Mostramos los primeros 10 para no saturar
        print(f"    - [{type}]: {log}")

    print(f"\n[+] TOP 5 DIRECCIONES IP:")
    for ip, count in Counter(ips).most_common(5):
        print(f"    - {ip}: {count} solicitudes")

    print(f"\n[+] DISTRIBUCIÓN DE CÓDIGOS DE ESTADO:")
    for code, count in Counter(status_codes).items():
        print(f"    - HTTP {code}: {count}")

    print("\n" + "="*20 + " RESULTADOS PUNTO D " + "="*20)
    counts = list(hourly_counts.values())
    mean = np.mean(counts)
    std = np.std(counts)
    threshold = 3.0
    anomalies = []

    for hour, count in sorted(hourly_counts.items()):
        z = (count - mean) / std if std > 0 else 0
        if z > threshold:
            print(f"[ANOMALY] {hour}:00 — {count} requests (z={z:.1f}σ, threshold={threshold}σ)")
            anomalies.append(f"[ANOMALY] {hour}:00 — {count} requests (z={z:.1f}σ, threshold={threshold}σ)")

    return attack_matches, Counter(ips).most_common(5), Counter(status_codes), anomalies

if __name__ == "__main__":
    analyze_web()
