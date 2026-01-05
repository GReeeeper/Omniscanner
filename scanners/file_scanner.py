import re
from rich.console import Console
from rich.table import Table

console = Console()

def scan_files(filepath):
    console.print(f"\n[bold cyan][*] Scanning file for secrets: {filepath}...[/bold cyan]")
    patterns = {
        "Email": r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        "Generic Key": r'api_key=["\']([a-zA-Z0-9]{20,})["\']'
    }
    
    table = Table(title=f"Secrets Found in {filepath}")
    table.add_column("Type", style="magenta")
    table.add_column("Line", justify="right", style="cyan")
    table.add_column("Match", style="yellow")
    
    results = []
    found_secrets = False
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            for line_num, line in enumerate(f, 1):
                for name, pattern in patterns.items():
                    matches = re.findall(pattern, line)
                    for match in matches:
                        found_secrets = True
                        table.add_row(name, str(line_num), match)
                        results.append({"type": name, "line": line_num, "match": match})
            
            if found_secrets:
                console.print(table)
            else:
                console.print("[bold green][+] No obvious secrets found.[/bold green]")
                
    except FileNotFoundError:
        console.print("[bold red][!] File not found.[/bold red]")
        results = [{"error": "File not found"}]
        
    return results
