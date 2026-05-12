import argparse, subprocess, json, os, re, sys
from datetime import datetime

class ReconTool:
    def __init__(self, target, mode, output_dir, verbose):
        self.target = target
        self.mode = mode or ("ip" if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", target) else "domain")
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.output_dir = output_dir or f"./recon_{target.replace('.', '_')}_{ts}"
        self.verbose = verbose
        self.results = {}
        
        if not os.path.exists(self.output_dir): os.makedirs(self.output_dir)
        self.audit_path = os.path.join(self.output_dir, "audit.log")

    def log_audit(self, command, status):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.audit_path, "a") as f:
            f.write(f"[{timestamp}] CMD: {command} | STATUS: {status}\n")
        if self.verbose: sys.stderr.write(f"[*] {status}: {command}\n")

    def run_cmd(self, name, cmd_list):
        try:
            res = subprocess.run(cmd_list, capture_output=True, text=True, timeout=65)
            if res.returncode == 0:
                self.results[name] = res.stdout
                self.log_audit(" ".join(cmd_list), "SUCCESS")
            else:
                self.results[name] = f"Error: {res.stderr}"
                self.log_audit(" ".join(cmd_list), "FAILED")
        except Exception as e:
            self.results[name] = f"Exception: {str(e)}"
            self.log_audit(" ".join(cmd_list), "ERROR")

    def run(self):
        if self.mode == "domain":
            self.run_cmd("whois", ["whois", self.target])
            self.run_cmd("dig", ["dig", self.target, "A", "MX", "NS", "TXT", "+short"])
            self.run_cmd("http_headers", ["curl", "-I", "-s", "--max-time", "5", self.target])
        else:
            self.run_cmd("nmap", ["nmap", "-sV", "--open", "--top-ports", "100", self.target])
            self.run_cmd("reverse_dns", ["dig", "-x", self.target, "+short"])
            self.run_cmd("whois_ip", ["whois", self.target])
        
        self.save_json()
        self.save_report()

    def save_json(self):
        with open(os.path.join(self.output_dir, "results.json"), "w") as f:
            json.dump(self.results, f, indent=4)

    def save_report(self):
        with open(os.path.join(self.output_dir, "report.md"), "w") as f:
            f.write(f"# Reporte de Reconocimiento: {self.target}\n\n")
            f.write("## 1. Resumen de Hallazgos\n| Herramienta | Estado |\n|---|---|\n")
            for k in self.results:
                f.write(f"| {k} | {'✅' if 'Error' not in self.results[k] else '❌'} |\n")
            
            if "http_headers" in self.results:
                f.write("\n## 2. Análisis de Seguridad (Headers)\n")
                headers = self.results["http_headers"].lower()
                missing = []
                for h in ["content-security-policy", "strict-transport-security", "x-frame-options"]:
                    if h not in headers: missing.append(h.upper())
                
                if missing:
                    f.write(f"⚠️ **Atención:** Faltan los siguientes encabezados: {', '.join(missing)}\n")
                else:
                    f.write("✅ Todos los encabezados de seguridad básicos están presentes.\n")

            f.write("\n## 3. Resultados Detallados\n")
            for k, v in self.results.items():
                f.write(f"### {k}\n```text\n{v}\n```\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("target")
    parser.add_argument("--mode", choices=["domain", "ip"])
    parser.add_argument("--output")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()
    ReconTool(args.target, args.mode, args.output, args.verbose).run()
