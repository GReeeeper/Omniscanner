import argparse
import sys
import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.table import Table
from rich import box
from scanners import (
    network_scanner, web_scanner, file_scanner, 
    ssl_scanner, dir_scanner, local_scanner, 
    subdomain_scanner, dns_scanner, cms_scanner,
    wifi_scanner
)
from reporter import Reporter

console = Console()
reporter = Reporter()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    banner = r"""
   ____                  _ _____                 
  / __ \                (_) ____|                
 | |  | |_ __ ___  _ __  _| (___   ___ __ _ _ __ 
 | |  | | '_ ` _ \| '_ \| |\___ \ / __/ _` | '_ \\
 | |__| | | | | | | | | | |____) | (_| (_| | | | |
  \____/|_| |_| |_|_| |_|_|_____/ \___\__,_|_| |_|
    """
    console.print(Panel(banner, title="[bold white]v2.2 (Pro)[/bold white]", subtitle="[italic]Ultimate Security Suite[/italic]", style="bold blue", border_style="blue"))

def show_menu():
    table = Table(show_header=True, header_style="bold magenta", box=box.ROUNDED, expand=True)
    table.add_column("ID", justify="center", style="cyan", width=4)
    table.add_column("Module", style="white")
    table.add_column("Description", style="dim")
    
    table.add_row("1", "Network Scanner", "Scan open ports on target")
    table.add_row("2", "Web Scanner", "Check HTTP Security Headers")
    table.add_row("3", "File Scanner", "Find secrets in local files")
    table.add_row("4", "SSL Scanner", "Validate SSL Certificates")
    table.add_row("5", "Directory Scanner", "Find hidden web paths")
    table.add_row("6", "Intruder Scan", "Find devices on local network")
    table.add_row("7", "Subdomain Scanner", "Discover subdomains via OSINT")
    table.add_row("8", "DNS Scanner", "Deep DNS Record Audit")
    table.add_row("9", "CMS Detector", "Identify Website Technologies")
    table.add_row("10", "WiFi Security", "Analyze nearby WiFi Networks")
    table.add_row("0", "Exit", "Close OmniScan")
    
    console.print(table)

def interactive_mode():
    while True:
        clear_screen()
        print_banner()
        show_menu()
        
        choice = IntPrompt.ask("\n[bold yellow]Select a Module[/bold yellow]", choices=[str(i) for i in range(11)])
        
        if choice == 0:
            console.print("[bold red]Goodbye![/bold red]")
            break
            
        result = None
        scan_type = ""
        target = ""

        try:
            console.line()
            console.rule(f"[bold cyan]Mode Started[/bold cyan]")
            
            if choice == 1:
                target = Prompt.ask("Enter Target IP/Domain")
                ports_str = Prompt.ask("Enter Ports (space separated)", default="21 22 80 443 8080")
                ports = [int(p) for p in ports_str.split()]
                result = network_scanner.scan_ports(target, ports)
                scan_type = "network"
            elif choice == 2:
                target = Prompt.ask("Enter Target URL")
                result = web_scanner.scan_headers(target)
                scan_type = "web"
            elif choice == 3:
                target = Prompt.ask("Enter File Path")
                result = file_scanner.scan_files(target)
                scan_type = "file"
            elif choice == 4:
                target = Prompt.ask("Enter Target Host (e.g. google.com)")
                result = ssl_scanner.scan_ssl(target)
                scan_type = "ssl"
            elif choice == 5:
                target = Prompt.ask("Enter Target URL")
                result = dir_scanner.scan_directories(target)
                scan_type = "dir"
            elif choice == 6:
                target = Prompt.ask("Enter Local IP Range", default="192.168.1")
                result = local_scanner.scan_local_network(target)
                scan_type = "local"
            elif choice == 7:
                target = Prompt.ask("Enter Domain")
                result = subdomain_scanner.scan_subdomains(target)
                scan_type = "subdomain"
            elif choice == 8:
                target = Prompt.ask("Enter Domain")
                result = dns_scanner.scan_dns(target)
                scan_type = "dns"
            elif choice == 9:
                target = Prompt.ask("Enter URL")
                result = cms_scanner.detect_cms(target)
                scan_type = "cms"
            elif choice == 10:
                target = "Nearby Networks"
                result = wifi_scanner.scan_wifi()
                scan_type = "wifi"
                
            if result is not None:
                console.print()
                save = Prompt.ask("Save this report?", choices=["y", "n"], default="n")
                if save == "y":
                    filename = f"scan_{scan_type}_{target.replace('/', '_').replace(':', '')}.json"
                    reporter.add_result(scan_type, target, result)
                    reporter.save_json(filename)

        except KeyboardInterrupt:
            console.print("\n[bold red]Operation Cancelled.[/bold red]")
        except Exception as e:
            console.print(f"\n[bold red]An unexpected error occurred: {e}[/bold red]")
            
        Prompt.ask("\n[dim]Press Enter to return to menu...[/dim]")

def main():
    if len(sys.argv) == 1:
        interactive_mode()
        return

    # CLI Mode (kept as is for scripting compatibility)
    print_banner()
    
    parser = argparse.ArgumentParser(description="OmniScan: Ultimate Security Suite")
    parser.add_argument("--report", action="store_true", help="Save results to JSON")
    
    subparsers = parser.add_subparsers(dest="mode", help="Choose a scanning mode")

    # Network
    net_parser = subparsers.add_parser("network", help="Scan open ports")
    net_parser.add_argument("target", help="IP address or Domain")
    net_parser.add_argument("--ports", nargs="+", type=int, default=[21, 22, 80, 443], help="List of ports to scan")

    # Web
    web_parser = subparsers.add_parser("web", help="Scan HTTP Headers")
    web_parser.add_argument("url", help="Target URL")

    # File
    file_parser = subparsers.add_parser("file", help="Scan a file for secrets")
    file_parser.add_argument("path", help="Path to file")

    # SSL
    ssl_parser = subparsers.add_parser("ssl", help="Check SSL Certificate")
    ssl_parser.add_argument("host", help="Target Host")

    # Directory
    dir_parser = subparsers.add_parser("dir", help="Scan for common directories")
    dir_parser.add_argument("url", help="Target URL")
    
    # Local (Intruder)
    local_parser = subparsers.add_parser("local", help="Scan local network for intruders")
    local_parser.add_argument("ip_range", help="IP Range (e.g. 192.168.1)")
    
    # Subdomain
    sub_parser = subparsers.add_parser("subdomain", help="Find subdomains")
    sub_parser.add_argument("domain", help="Target Domain")
    
    # DNS
    dns_parser = subparsers.add_parser("dns", help="Get DNS Records")
    dns_parser.add_argument("domain", help="Target Domain")
    
    # CMS
    cms_parser = subparsers.add_parser("cms", help="Detect CMS")
    cms_parser.add_argument("url", help="Target URL")

    # WiFi
    wifi_parser = subparsers.add_parser("wifi", help="Scan for WiFi Networks")

    args = parser.parse_args()
    
    result = None
    target = ""
    scan_type = args.mode

    if args.mode == "network":
        target = args.target
        result = network_scanner.scan_ports(args.target, args.ports)
    elif args.mode == "web":
        target = args.url
        result = web_scanner.scan_headers(args.url)
    elif args.mode == "file":
        target = args.path
        result = file_scanner.scan_files(args.path)
    elif args.mode == "ssl":
        target = args.host
        result = ssl_scanner.scan_ssl(args.host)
    elif args.mode == "dir":
        target = args.url
        result = dir_scanner.scan_directories(args.url)
    elif args.mode == "local":
        target = args.ip_range
        result = local_scanner.scan_local_network(args.ip_range)
    elif args.mode == "subdomain":
        target = args.domain
        result = subdomain_scanner.scan_subdomains(args.domain)
    elif args.mode == "dns":
        target = args.domain
        result = dns_scanner.scan_dns(args.domain)
    elif args.mode == "cms":
        target = args.url
        result = cms_scanner.detect_cms(args.url)
    elif args.mode == "wifi":
        target = "Nearby Networks"
        result = wifi_scanner.scan_wifi()

    if args.report and result is not None:
        reporter.add_result(scan_type, target, result)
        reporter.save_json()

if __name__ == "__main__":
    main()
