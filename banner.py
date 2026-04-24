import random
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

BANNER_ART = r"""
__________             ._____________.__         .__       .___
\______   \ ____   __| _/   _____/|  |__   ____ |  |    __| _/
 |       _// __ \ / __ | \_____  \ |  |  \_/ __ \|  |   / __ | 
 |    |   \  ___// /_/ | /        \|   Y  \  ___/|  |__/ /_/ | 
 |____|_  /\___  >____ |/_______  /|___|  /\___  >____/\____ | 
        \/     \/     \/        \/      \/     \/           \/ 
                                  AUTONOMOUS AI PENTEST AGENT
"""

SHIELD_QUOTES = [
    "Your perimeter is our playground.",
    "Bypassing firewalls with recursive intelligence.",
    "Shielded from detection, lethal in execution.",
    "RedShield: The final word in autonomous security.",
    "Evolving threats demand evolving intelligence."
]

def print_banner():
    banner_text = Text(BANNER_ART, style="bold red")
    console.print(banner_text)
    
    # Pro-Level Status Console
    status_matrix = (
        "[bold cyan][ EXPLOIT ENGINE ][/bold cyan]  [green]METASPLOIT v6+ (RC-BASED)[/green]\n"
        "[bold cyan][ STEALTH MODULE ][/bold cyan]  [green]BASE64 OBFUSCATION ACTIVE[/green]\n"
        "[bold cyan][ LOG SHADOWING  ][/bold cyan]  [green]ENABLED (ENGAGEMENTS/ LOGS)[/green]"
    )
    console.print(Panel(status_matrix, title="[bold white]PRO-LEVEL CAPABILITY MATRIX[/]", border_style="blue", expand=False))
    
    # Mission Objectives (All Quotes)
    objectives = "\n".join([f"› [yellow]{q}[/yellow]" for q in SHIELD_QUOTES])
    console.print(Panel(objectives, title="[bold white]CORE MISSION DIRECTIVES[/]", border_style="red", expand=False))
    
    console.print(f"[bold blue]Version 2.5.0-cli (Hardened Edition)[/]")
    console.print(f"[bold white]Developed by RedShield AI Security Team[/]\n")

if __name__ == "__main__":
    print_banner()
