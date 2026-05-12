import auth_analysis
import log_analysis

susp_ips, target_users, auth_ratio = auth_analysis.analyze_auth()
web_attacks, top_web_ips, status_dist, anomalies = log_analysis.analyze_web()

with open("report.md", "w") as f:
    f.write("# Informe de Análisis de Seguridad\n\n")
    
    f.write("## 1. Análisis de Autenticación (auth.log)\n")
    f.write(f"- **IPs con >10 fallos:** {susp_ips}\n")
    f.write(f"- **Usuarios objetivo:** {target_users}\n")
    f.write(f"- **Ratio Fallidos/Exitosos:** {auth_ratio:.2f}\n\n")
    
    f.write("## 2. Análisis de Logs Web (access.log)\n")
    f.write(f"- **Top 5 IPs por volumen:** {top_web_ips}\n")
    f.write(f"- **Distribución de códigos HTTP:** {status_dist}\n")
    f.write("- **Ataques detectados (Primeros 5):**\n")
    for att in web_attacks[:5]: f.write(f"  - `{att}`\n")
    
    f.write("\n## 3. Detección de Anomalías (3-Sigma)\n")
    for anom in anomalies: f.write(f"- {anom}\n")

print("[+] Reporte consolidado en report.md")
