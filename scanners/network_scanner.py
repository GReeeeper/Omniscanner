import socket
import concurrent.futures
from rich.console import Console
from rich.table import Table
from rich.progress import Progress

console = Console()

def check_port(ip_address, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((ip_address, port))
        is_open = (result == 0)
        s.close()
        return port, is_open
    except Exception:
        return port, False

def scan_ports(ip_address, ports):
    console.print(f"\n[bold cyan][*] Starting Port Scan on {ip_address}...[/bold cyan]")
    
    open_ports = []
    
    with Progress() as progress:
        task = progress.add_task("[cyan]Scanning Ports...", total=len(ports))
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            future_to_port = {executor.submit(check_port, ip_address, port): port for port in ports}
            
            for future in concurrent.futures.as_completed(future_to_port):
                port, is_open = future.result()
                if is_open:
                    open_ports.append(port)
                progress.update(task, advance=1)

    table = Table(title=f"Scan Results for {ip_address}")
    table.add_column("Port", style="cyan")
    table.add_column("Status", style="green")
    
    results = []
    
    if open_ports:
        open_ports.sort()
        for port in open_ports:
            table.add_row(str(port), "OPEN")
            results.append({"port": port, "status": "OPEN"})
        console.print(table)
    else:
        console.print("[bold red]No open ports found.[/bold red]")
    
    return results
