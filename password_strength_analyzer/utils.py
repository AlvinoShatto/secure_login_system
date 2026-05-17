"""
Utility Module for Password Strength Analyzer
Contains helper functions for the application.
"""

import re
from colorama import Fore, Style, init

# Initialize colorama for cross-platform colored terminal output
init(autoreset=True)

def clear_screen():
    """Clear terminal screen."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    """Display ASCII art banner on startup."""
    banner = f"""
    {Fore.CYAN}
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║      PASSWORD STRENGTH ANALYZER                       ║
    ║      Cybersecurity Password Evaluation Tool           ║
    ║                                                        ║
    ║      Version 1.0.0                                    ║
    ║      Professional Security Assessment                ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
    {Style.RESET_ALL}
    """
    print(banner)

def print_menu():
    """Display main menu."""
    menu = f"""
    {Fore.GREEN}═══════════════════════════════════════════════{Style.RESET_ALL}
    {Fore.YELLOW}          MAIN MENU{Style.RESET_ALL}
    {Fore.GREEN}═══════════════════════════════════════════════{Style.RESET_ALL}
    
    1. {Fore.CYAN}Analyze Password{Style.RESET_ALL}
    2. {Fore.CYAN}View Password Rules{Style.RESET_ALL}
    3. {Fore.CYAN}Check Password Reuse{Style.RESET_ALL}
    4. {Fore.CYAN}Generate Strong Password{Style.RESET_ALL}
    5. {Fore.CYAN}View Security Tips{Style.RESET_ALL}
    6. {Fore.CYAN}Exit{Style.RESET_ALL}
    
    {Fore.GREEN}═══════════════════════════════════════════════{Style.RESET_ALL}
    """
    print(menu)

def print_strength_indicator(strength, score):
    """
    Print password strength indicator with color.
    
    Args:
        strength (str): Strength level (Weak, Medium, Strong)
        score (int): Strength score (0-100)
    """
    if strength == "Weak":
        color = Fore.RED
        symbol = "●" * 1 + "○" * 4
    elif strength == "Medium":
        color = Fore.YELLOW
        symbol = "●" * 2 + "○" * 3
    else:  # Strong
        color = Fore.GREEN
        symbol = "●" * 4 + "○" * 1
    
    print(f"\n{color}┌─────────────────────────────────┐{Style.RESET_ALL}")
    print(f"{color}│ Strength: {strength:15} {symbol:8} │{Style.RESET_ALL}")
    print(f"{color}│ Score: {score}/100{' ':20} │{Style.RESET_ALL}")
    print(f"{color}└─────────────────────────────────┘{Style.RESET_ALL}")

def print_success(message):
    """Print success message."""
    print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")

def print_warning(message):
    """Print warning message."""
    print(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")

def print_error(message):
    """Print error message."""
    print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")

def print_info(message):
    """Print info message."""
    print(f"{Fore.CYAN}ℹ {message}{Style.RESET_ALL}")

def get_input(prompt):
    """
    Get user input with styled prompt.
    
    Args:
        prompt (str): Input prompt
        
    Returns:
        str: User input
    """
    return input(f"{Fore.CYAN}➜ {prompt}{Style.RESET_ALL}")

def validate_email(email):
    """
    Validate email format.
    
    Args:
        email (str): Email to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def print_section(title):
    """
    Print section header.
    
    Args:
        title (str): Section title
    """
    print(f"\n{Fore.GREEN}{'='*50}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{title.center(50)}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}{'='*50}{Style.RESET_ALL}\n")

def pause():
    """Pause execution and wait for user input."""
    input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
