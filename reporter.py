import json
import datetime
from rich.console import Console

console = Console()

class Reporter:
    def __init__(self):
        self.data = {
            "timestamp": str(datetime.datetime.now()),
            "scans": {}
        }
        
    def add_result(self, scan_type, target, result):
        if scan_type not in self.data["scans"]:
            self.data["scans"][scan_type] = []
        
        self.data["scans"][scan_type].append({
            "target": target,
            "result": result
        })
        
    def save_json(self, filename="scan_report.json"):
        try:
            with open(filename, 'w') as f:
                json.dump(self.data, f, indent=4)
            console.print(f"[bold green][+] Report saved to {filename}[/bold green]")
        except Exception as e:
            console.print(f"[bold red][!] Failed to save report: {e}[/bold red]")
            
    # Placeholder for HTML report (future expansion)
    def save_html(self, filename="scan_report.html"):
        pass
