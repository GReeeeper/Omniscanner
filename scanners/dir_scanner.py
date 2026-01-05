import requests
import concurrent.futures
from rich.console import Console
from rich.table import Table
from rich.progress import Progress

console = Console()

# Essential paths to check
COMMON_PATHS = [
    ".env", ".git/HEAD", "admin/", "administrator/", "login/",
    "wp-admin/", "backup/", "bak/", "config.php", "config.json",
    "robots.txt", "sitemap.xml", ".DS_Store", "dashboard/",
    "api/", ".htaccess", "server-status", "web.config"
]

def check_path(url, path):
    user_agent = {'User-Agent': 'OmniScan/1.0'}
    full_url = f"{url.rstrip('/')}/{path.lstrip('/')}"
    try:
        response = requests.head(full_url, headers=user_agent, timeout=3, allow_redirects=True)
        if response.status_code != 404:
            return path, response.status_code
    except:
        pass
    return path, None

def scan_directories(url):
    if not url.startswith("http"):
        url = "https://" + url
        
    console.print(f"\n[bold cyan][*] Starting Directory Scan on {url}...[/bold cyan]")
    
    found_paths = []
    results = []
    
    with Progress() as progress:
        task = progress.add_task("[cyan]Scanning Paths...", total=len(COMMON_PATHS))
        
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            future_to_path = {executor.submit(check_path, url, path): path for path in COMMON_PATHS}
            
            for future in concurrent.futures.as_completed(future_to_path):
                path, status_code = future.result()
                if status_code:
                    found_paths.append((path, status_code))
                progress.update(task, advance=1)
    
    if found_paths:
        table = Table(title=f"Directory Scan Results: {url}")
        table.add_column("Path", style="cyan")
        table.add_column("Status Code", style="yellow")
        
        for path, status in found_paths:
            if status == 200:
                status_str = f"[green]{status}[/green]"
            elif status == 403:
                status_str = f"[red]{status} (Forbidden)[/red]"
            else:
                status_str = str(status)
            table.add_row(path, status_str)
            results.append({"path": path, "status_code": status})
        
        console.print(table)
    else:
        console.print("[bold yellow]No interesting paths found from the quick list.[/bold yellow]")
        
    return results
