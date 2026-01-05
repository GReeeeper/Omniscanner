import dns.resolver
from rich.console import Console
from rich.table import Table

console = Console()

def scan_dns(domain):
    console.print(f"\n[bold cyan][*] Getting DNS Records for {domain}...[/bold cyan]")
    
    record_types = ['A', 'MX', 'NS', 'TXT', 'CNAME']
    results = {}
    
    table = Table(title=f"DNS Records: {domain}")
    table.add_column("Type", style="magenta")
    table.add_column("Value", style="yellow")
    
    found_any = False
    
    for rtype in record_types:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            record_list = []
            for rdata in answers:
                value = rdata.to_text()
                table.add_row(rtype, value)
                record_list.append(value)
            results[rtype] = record_list
            found_any = True
        except dns.resolver.NoAnswer:
            pass
        except dns.resolver.NXDOMAIN:
            console.print(f"[bold red][!] Domain {domain} does not exist.[/bold red]")
            results["error"] = "NXDOMAIN"
            return results
        except Exception:
            pass
            
    if found_any:
        console.print(table)
    else:
        console.print("[bold red]No records found (or query failed).[/bold red]")
        
    return results
