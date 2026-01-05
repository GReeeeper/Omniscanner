import requests
from rich.console import Console
from rich.panel import Panel

console = Console()

def detect_cms(url):
    if not url.startswith("http"):
        url = "https://" + url
        
    console.print(f"\n[bold cyan][*] Detecting CMS for {url}...[/bold cyan]")
    
    cms = "Unknown"
    confidence = 0
    results = {}
    
    try:
        user_agent = {'User-Agent': 'OmniScan/1.0'}
        response = requests.get(url, headers=user_agent, timeout=5)
        content = response.text.lower()
        headers = response.headers
        
        # WordPress
        if "wp-content" in content or "wp-includes" in content:
            cms = "WordPress"
            confidence += 50
        if "generator" in content and "wordpress" in content:
            cms = "WordPress"
            confidence += 50
            
        # Joomla
        if "joomla" in content or "/templates/" in content:
            if cms == "Unknown":
                cms = "Joomla"
                confidence += 30
            elif cms == "Joomla":
                confidence += 30
                
        # Drupal
        if "drupal" in content or "sites/all" in content:
             if cms == "Unknown":
                cms = "Drupal"
                confidence += 30
             elif cms == "Drupal":
                confidence += 30
        
        # Generator Header check
        if 'x-generator' in headers:
            gen = headers['x-generator'].lower()
            if "wordpress" in gen:
                cms = "WordPress"
                confidence = 100
            elif "drupal" in gen:
                cms = "Drupal"
                confidence = 100
            elif "joomla" in gen:
                cms = "Joomla"
                confidence = 100
        
        if cms != "Unknown":
            color = "green"
            console.print(Panel(f"[bold {color}]Detected CMS: {cms} (Confidence: {min(confidence, 100)}%)[/bold {color}]", title="CMS Detector"))
        else:
            console.print("[yellow]Could not detect CMS (might be custom or hidden).[/yellow]")
            
        results = {"cms": cms, "confidence": min(confidence, 100)}
        
    except Exception as e:
        console.print(f"[bold red][!] CMS Detection failed: {e}[/bold red]")
        results = {"error": str(e)}
        
    return results
