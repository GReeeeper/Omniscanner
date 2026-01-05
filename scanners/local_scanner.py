import subprocess
import platform
import concurrent.futures
from rich.console import Console
from rich.table import Table
from rich.progress import Progress

console = Console()

def ping_host(ip):
    # Cross-platform ping command
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    command = ['ping', param, '1', ip]
    
    try:
        # Redirect output to prevent clutter
        result = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return ip, result.returncode == 0
    except:
        return ip, False

def scan_local_network(ip_range):
    # ip_range example: "192.168.1" (will scan 192.168.1.1 to 192.168.1.254)
    console.print(f"\n[bold cyan][*] Scanning Local Network: {ip_range}.1 - 254...[/bold cyan]")
    
    live_hosts = []
    
    # Generate ALL IPs first
    ips = [f"{ip_range}.{i}" for i in range(1, 255)]
    
    with Progress() as progress:
        task = progress.add_task("[cyan]Pinging Hosts...", total=len(ips))
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=50) as executor:
            future_to_ip = {executor.submit(ping_host, ip): ip for ip in ips}
            
            for future in concurrent.futures.as_completed(future_to_ip):
                ip, is_alive = future.result()
                if is_alive:
                    live_hosts.append(ip)
                progress.update(task, advance=1)
                
    results = []
    
    if live_hosts:
        # Sort by last octet
        live_hosts.sort(key=lambda ip: int(ip.split('.')[-1]))
        
        table = Table(title=f"Live Hosts on {ip_range}.x")
        table.add_column("IP Address", style="green")
        table.add_column("Status", style="bold")
        
        for host in live_hosts:
            table.add_row(host, "ONLINE")
            results.append({"ip": host, "status": "ONLINE"})
            
        console.print(table)
    else:
        console.print("[bold red]No active devices found (or ping blocked).[/bold red]")
        
    return results
