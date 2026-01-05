import ssl
import socket
import datetime
from rich.console import Console
from rich.table import Table

console = Console()

def scan_ssl(host):
    port = 443
    console.print(f"\n[bold cyan][*] Checking SSL Certificate for {host}...[/bold cyan]")
    
    context = ssl.create_default_context()
    results = {}
    
    try:
        with socket.create_connection((host, port)) as sock:
            with context.wrap_socket(sock, server_hostname=host) as ssock:
                cert = ssock.getpeercert()
                
                # Parse dates
                not_before = datetime.datetime.strptime(cert['notBefore'], '%b %d %H:%M:%S %Y %Z')
                not_after = datetime.datetime.strptime(cert['notAfter'], '%b %d %H:%M:%S %Y %Z')
                remaining = not_after - datetime.datetime.utcnow()
                
                # Parse Issuer/Subject
                issuer = dict(x[0] for x in cert['issuer'])
                subject = dict(x[0] for x in cert['subject'])
                
                common_name = subject.get('commonName', 'Unknown')
                issuer_name = issuer.get('commonName', 'Unknown')
                
                table = Table(title=f"SSL Certificate Details: {host}")
                table.add_column("Property", style="cyan")
                table.add_column("Value", style="yellow")
                
                table.add_row("Issued To", common_name)
                table.add_row("Issued By", issuer_name)
                table.add_row("Valid From", str(not_before))
                table.add_row("Valid Until", str(not_after))
                
                # Check expiration
                if remaining.days < 0:
                    status = f"[bold red]EXPIRED ({abs(remaining.days)} days ago)[/bold red]"
                    status_simple = "EXPIRED"
                elif remaining.days < 30:
                    status = f"[bold yellow]EXPIRING SOON ({remaining.days} days left)[/bold yellow]"
                    status_simple = "EXPIRING_SOON"
                else:
                    status = f"[bold green]VALID ({remaining.days} days left)[/bold green]"
                    status_simple = "VALID"
                
                table.add_row("Status", status)
                console.print(table)
                
                results = {
                    "issued_to": common_name,
                    "issued_by": issuer_name,
                    "valid_from": str(not_before),
                    "valid_until": str(not_after),
                    "days_left": remaining.days,
                    "status": status_simple
                }
                
    except Exception as e:
        console.print(f"[bold red][!] SSL Scan Failed: {e}[/bold red]")
        results["error"] = str(e)
        
    return results
