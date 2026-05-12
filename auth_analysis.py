import re
from collections import Counter

def analyze_auth():
    failed_ips = []
    targeted_users = []
    success_count = 0
    fail_count = 0

    with open("auth.log", "r") as f:
        for line in f:
            if "Failed password" in line:
                fail_count += 1
                match = re.search(r"for (\w+) from ([\d.]+)", line)
                if match:
                    targeted_users.append(match.group(1))
                    failed_ips.append(match.group(2))
            elif "Accepted publickey" in line:
                success_count += 1

    ip_counts = Counter(failed_ips)
    suspicious_ips = sorted([(ip, count) for ip, count in ip_counts.items() if count > 10], 
                            key=lambda x: x[1], reverse=True)

    top_users = Counter(targeted_users).most_common()

    ratio = fail_count / success_count if success_count > 0 else fail_count

    return suspicious_ips, top_users, ratio

if __name__ == "__main__":
    ips, users, ratio = analyze_auth()
    print(f"IPs sospechosas: {ips}")
    print(f"Usuarios objetivo: {users}")
    print(f"Ratio fallidos/exitosos: {ratio:.2f}")
