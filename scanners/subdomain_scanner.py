import requests
from rich.console import Console
from rich.table import Table

console = Console()

def scan_subdomains(domain):
    console.print(f"\n[bold cyan][*] Quering crt.sh for subdomains of {domain}...[/bold cyan]")
    
    url = f"https://crt.sh/?q=%.{domain}&output=json"
    results = []
    
    try:
        user_agent = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=user_agent, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # Use set to dedup
            subdomains = set()
            
            for entry in data:
                name_value = entry['name_value']
                # entry can contain multiple domains sep by newline
                for sub in name_value.split('\n'):
                    if domain in sub and "*" not in sub:
                         subdomains.add(sub.lower())
            
            # Sorted list
            sorted_subs = sorted(list(subdomains))
            
            table = Table(title=f"Subdomains Found: {domain}")
            table.add_column("#", style="cyan")
            table.add_column("Subdomain", style="green")
            
            for i, sub in enumerate(sorted_subs, 1):
                table.add_row(str(i), sub)
                results.append(sub)
                
            if results:
                 # Limit console output if too many
                if len(results) > 20:
                    console.print(f"[yellow]Found {len(results)} subdomains. Showing first 20 in table...[/yellow]")
                    # Recreate table with just 20
                    table = Table(title=f"Subdomains Found: {domain} (Top 20)")
                    table.add_column("#", style="cyan")
                    table.add_column("Subdomain", style="green")
                    for i, sub in enumerate(sorted_subs[:20], 1):
                         table.add_row(str(i), sub)
                     
                console.print(table)
            else:
                console.print("[bold red]No subdomains found.[/bold red]")
                
        else:
             console.print(f"[bold red][!] crt.sh returned status {response.status_code}[/bold red]")
             results = {"error": f"Status {response.status_code}"}
             
    except Exception as e:
        console.print(f"[bold red][!] Subdomain scan failed: {e}[/bold red]")
        results = {"error": str(e)}
        
    return results
