import subprocess
import shutil
from rich.console import Console
from rich.table import Table

console = Console()

def scan_wifi():
    console.print("\n[bold cyan][*] Scanning for WiFi Networks (Defensive Analysis)...[/bold cyan]")
    
    # Check if nmcli exists
    if not shutil.which("nmcli"):
        console.print("[bold red][!] Error: 'nmcli' is not installed or not in PATH.[/bold red]")
        console.print("[yellow]This scanner requires NetworkManager (common on Linux).[/yellow]")
        return {"error": "nmcli not found"}

    try:
        # Run nmcli to list wifi
        # -t: terse (machine readable), -f: fields
        # fields: SSID, SIGNAL, SECURITY
        command = ["nmcli", "-t", "-f", "SSID,SIGNAL,SECURITY", "dev", "wifi"]
        result = subprocess.run(command, capture_output=True, text=True)
        
        if result.returncode != 0:
            console.print(f"[bold red][!] Scan failed: {result.stderr.strip()}[/bold red]")
            return {"error": result.stderr.strip()}
            
        output = result.stdout.strip().split('\n')
        
        results = []
        table = Table(title="WiFi Network Security Analysis")
        table.add_column("SSID", style="cyan")
        table.add_column("Signal", style="white")
        table.add_column("Security", style="yellow")
        table.add_column("Risk Level", style="bold")
        
        seen_ssids = set()
        
        for line in output:
            if not line: continue
            # Output format is SSID:SIGNAL:SECURITY
            # But SSID logic is tricky if it contains colons (escape chars). 
            # nmcli escapes colons with backslash.
            # Simplified parsing: value split by last 2 colons? No, SSID is variable len.
            # actually nmcli -t escapes ':' as '\:'
            
            # Helper to split respecting escapes
            parts = []
            current = ""
            escape = False
            for char in line:
                if escape:
                    current += char
                    escape = False
                elif char == '\\':
                    escape = True
                elif char == ':':
                    parts.append(current)
                    current = ""
                else:
                    current += char
            parts.append(current)
            
            if len(parts) < 3: continue
            
            ssid = parts[0]
            signal = parts[1]
            security = parts[2]
            
            # Skip duplicates (BSSIDs show as duplicates with same SSID)
            if ssid in seen_ssids or not ssid:
                continue
            seen_ssids.add(ssid)
            
            risk_level = "[green]SAFE[/green]"
            sec_upper = security.upper()
            
            if "WEP" in sec_upper:
                risk_level = "[bold red]CRITICAL (WEP)[/bold red]"
            elif "WPA1" in sec_upper or "TKIP" in sec_upper:
                risk_level = "[bold red]HIGH (Legacy WPA)[/bold red]"
            elif not security:
                risk_level = "[bold yellow]WARNING (Open/Unencrypted)[/bold yellow]"
                security = "OPEN"
            elif "WPA2" in sec_upper or "WPA3" in sec_upper:
                risk_level = "[green]SAFE[/green]"
                
            table.add_row(ssid, f"{signal}%", security, risk_level)
            
            results.append({
                "ssid": ssid,
                "signal": signal,
                "security": security,
                "risk_analysis": risk_level.replace("[", "<").replace("]", ">") # Simple stripping
            })

        console.print(table)
        return results

    except Exception as e:
        console.print(f"[bold red][!] Unexpected error: {e}[/bold red]")
        return {"error": str(e)}
