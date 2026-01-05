import requests
from rich.console import Console
from rich.table import Table

console = Console()

def scan_headers(url):
    console.print(f"\n[bold cyan][*] Checking Headers for {url}...[/bold cyan]")
    if not url.startswith("http"):
        url = "https://" + url
    
    results = {}
    
    try:
        user_agent = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=user_agent)
        headers = response.headers
        secure_headers = ['X-Frame-Options', 'Content-Security-Policy', 'Strict-Transport-Security']
        
        table = Table(title="Security Headers Analysis")
        table.add_column("Header", style="cyan")
        table.add_column("Status", style="bold")
        
        for h in secure_headers:
            if h in headers:
                table.add_row(h, "[green]FOUND[/green]")
                results[h] = "FOUND"
            else:
                table.add_row(h, "[red]MISSING[/red]")
                results[h] = "MISSING"
                
        console.print(table)
        
    except Exception as e:
        console.print(f"[bold red][!] Connection failed: {e}[/bold red]")
        results["error"] = str(e)
        
    return results
