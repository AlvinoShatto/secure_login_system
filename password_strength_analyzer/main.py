"""
Main Application Module for Password Strength Analyzer
CLI application entry point with interactive menu system.
"""

import sys
import hashlib
from logger import app_logger
from analyzer import analyzer
from generator import generator
from database import db
from utils import (
    clear_screen, print_banner, print_menu, print_section, print_strength_indicator,
    print_success, print_warning, print_error, print_info, get_input, pause
)

class PasswordAnalyzerApp:
    """
    Main application class for Password Strength Analyzer.
    Handles CLI menu system and user interactions.
    """
    
    def __init__(self):
        """Initialize the application."""
        self.running = True
        app_logger.info("Application started")
    
    def run(self):
        """Run the main application loop."""
        clear_screen()
        print_banner()
        
        while self.running:
            print_menu()
            choice = get_input("Select an option (1-6): ").strip()
            
            if choice == "1":
                self.analyze_password()
            elif choice == "2":
                self.view_password_rules()
            elif choice == "3":
                self.check_password_reuse()
            elif choice == "4":
                self.generate_password()
            elif choice == "5":
                self.view_security_tips()
            elif choice == "6":
                self.exit_app()
            else:
                print_error("Invalid option. Please select 1-6.")
                pause()
        
        clear_screen()
        print_success("Thank you for using Password Strength Analyzer!")
        db.close()
        app_logger.info("Application terminated normally")
    
    def analyze_password(self):
        """Menu option 1: Analyze a password."""
        clear_screen()
        print_section("PASSWORD STRENGTH ANALYSIS")
        
        try:
            password = get_input("Enter password to analyze (or 'q' to quit): ")
            
            if password.lower() == 'q':
                return
            
            if len(password) == 0:
                print_error("Password cannot be empty!")
                pause()
                return
            
            # Analyze password
            result = analyzer.analyze(password)
            
            # Display results
            print_strength_indicator(result['strength'], result['overall_score'])
            
            # Display detailed information
            print(f"\n{analyzer.get_detailed_report()}")
            
            # Calculate and display SHA-256 hash
            password_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
            print(f"\nSHA-256 Hash (Partial): {analyzer.get_hash_display(password_hash)}")
            
            # Check for password reuse
            is_reused = db.is_password_reused(password)
            if is_reused:
                print_warning("⚠ This password has been used before!")
                print_warning("For security, we recommend using a new unique password.")
            else:
                print_success("✓ This is a new password (not in reuse history)")
            
            # Ask to save password
            save_choice = get_input("\nSave this password to reuse history? (y/n): ").strip().lower()
            if save_choice == 'y':
                username = get_input("Enter username (default: user): ").strip() or "user"
                if db.save_password(password, username):
                    print_success(f"✓ Password saved for user '{username}'")
                else:
                    print_warning("⚠ Password already exists in history")
            
            # Offer password suggestion
            if result['strength'] != "Strong":
                suggest = get_input("\nWould you like a stronger password suggestion? (y/n): ").strip().lower()
                if suggest == 'y':
                    self.show_password_suggestion(password)
        
        except Exception as e:
            print_error(f"Error during analysis: {str(e)}")
            app_logger.error(f"Analysis error: {str(e)}")
        
        pause()
    
    def show_password_suggestion(self, original_password):
        """Show password suggestions."""
        print_section("PASSWORD SUGGESTIONS")
        
        # Generate strong password
        strong_password = generator.generate(length=16)
        print(f"Suggested Strong Password: {strong_password}")
        
        # Analyze suggested password
        result = analyzer.analyze(strong_password)
        print_strength_indicator(result['strength'], result['overall_score'])
        
        print_info(f"Entropy: {result['entropy']} bits")
        print_info(f"Crack Time Estimate: {generator.estimate_crack_time(len(strong_password))}")
    
    def view_password_rules(self):
        """Menu option 2: View password rules."""
        clear_screen()
        print_section("PASSWORD SECURITY RULES")
        
        rules = """
╔═══════════════════════════════════════════════════════════════╗
║                  PASSWORD BEST PRACTICES                      ║
╚═══════════════════════════════════════════════════════════════╝

1. LENGTH REQUIREMENTS
   ├─ Minimum: 12 characters
   ├─ Recommended: 16+ characters
   └─ Longer passwords = harder to crack

2. CHARACTER DIVERSITY
   ├─ Use UPPERCASE letters (A-Z)
   ├─ Use lowercase letters (a-z)
   ├─ Use numbers (0-9)
   └─ Use special characters (!@#$%^&*)

3. AVOID WEAK PATTERNS
   ├─ No dictionary words
   ├─ No sequential characters (abc, 123)
   ├─ No personal information
   ├─ No repeated characters (aaa, 111)
   └─ No keyboard patterns (qwerty, asdf)

4. PASSWORD ENTROPY
   ├─ Higher entropy = more randomness
   ├─ Recommended: 50+ bits of entropy
   ├─ Entropy = log2(pool_size ^ length)
   └─ Diverse characters increase entropy

5. UNIQUE PASSWORDS
   ├─ Use different passwords for each account
   ├─ Store them securely
   ├─ Use a password manager
   └─ Never reuse passwords

6. SECURITY PRACTICES
   ├─ Change passwords periodically
   ├─ Never share passwords
   ├─ Avoid public WiFi for password entry
   ├─ Enable two-factor authentication
   └─ Be wary of phishing attempts

7. HASHING & STORAGE
   ├─ Passwords should be hashed with SHA-256 or bcrypt
   ├─ Never store plain text passwords
   ├─ Use salt for additional security
   └─ Regular security audits recommended

8. PASSWORD STRENGTH LEVELS
   ├─ Weak:   Score < 40   (≤2 character types, short)
   ├─ Medium: Score 40-70  (3+ character types, moderate)
   └─ Strong: Score > 70   (All character types, 12+ chars)

╚═══════════════════════════════════════════════════════════════╝
        """
        print(rules)
        pause()
    
    def check_password_reuse(self):
        """Menu option 3: Check for password reuse."""
        clear_screen()
        print_section("PASSWORD REUSE CHECK")
        
        try:
            password = get_input("Enter password to check for reuse: ")
            
            if len(password) == 0:
                print_error("Password cannot be empty!")
                pause()
                return
            
            if db.is_password_reused(password):
                print_warning("⚠ This password HAS been used before!")
                print_warning("⚠ Using the same password puts multiple accounts at risk!")
                print_info("Recommendation: Generate a new strong password instead")
            else:
                print_success("✓ This password is NEW (not in reuse history)")
                print_success("✓ Safe to use this password")
        
        except Exception as e:
            print_error(f"Error checking password reuse: {str(e)}")
            app_logger.error(f"Reuse check error: {str(e)}")
        
        pause()
    
    def generate_password(self):
        """Menu option 4: Generate a strong password."""
        clear_screen()
        print_section("STRONG PASSWORD GENERATOR")
        
        try:
            print("Select password generation options:\n")
            
            # Ask for length
            length_input = get_input("Enter password length (8-128, default 16): ").strip()
            length = int(length_input) if length_input else 16
            
            if not (8 <= length <= 128):
                print_error("Invalid length. Using default 16.")
                length = 16
            
            # Generate password
            password = generator.generate(length=length)
            
            print_section("GENERATED PASSWORD")
            print(f"\n┌{'─' * 40}┐")
            print(f"│ {password:38} │")
            print(f"└{'─' * 40}┘")
            
            # Analyze generated password
            result = analyzer.analyze(password)
            print_strength_indicator(result['strength'], result['overall_score'])
            
            # Display additional info
            print(f"\nEntropy: {result['entropy']} bits")
            print(f"Character Diversity: {'✓ Excellent' if result['overall_score'] >= 70 else '⚠ Good' if result['overall_score'] >= 40 else '✗ Needs Improvement'}")
            print(f"Estimated Crack Time: {generator.estimate_crack_time(length)}")
            
            # Option to generate passphrase
            passphrase_choice = get_input("\nWould you like a passphrase instead? (y/n): ").strip().lower()
            if passphrase_choice == 'y':
                passphrase = generator.generate_passphrase(word_count=4)
                print(f"\nGenerated Passphrase:\n┌{'─' * 40}┐")
                print(f"│ {passphrase:38} │")
                print(f"└{'─' * 40}┘")
        
        except ValueError as e:
            print_error(f"Invalid input: {str(e)}")
        except Exception as e:
            print_error(f"Error generating password: {str(e)}")
            app_logger.error(f"Generation error: {str(e)}")
        
        pause()
    
    def view_security_tips(self):
        """Menu option 5: View security tips."""
        clear_screen()
        print_section("CYBERSECURITY TIPS")
        
        tips = """
╔═══════════════════════════════════════════════════════════════╗
║              PROFESSIONAL SECURITY GUIDELINES                 ║
╚═══════════════════════════════════════════════════════════════╝

🔒 PASSWORD SECURITY
   • Use unique passwords for every account
   • Enable multi-factor authentication (MFA/2FA)
   • Store passwords in a password manager
   • Never share passwords via email or chat
   • Change passwords immediately if compromised

🛡️ ACCOUNT PROTECTION
   • Verify HTTPS when entering passwords
   • Use VPN on public WiFi
   • Log out when finished
   • Update security questions regularly
   • Monitor account activity for suspicious login

🔐 DATA SECURITY
   • Encrypt sensitive files
   • Use secure connection (TLS/SSL)
   • Keep software and systems updated
   • Regular backups of important data
   • Use antivirus software

📱 PERSONAL INFORMATION
   • Limit personal info on social media
   • Be cautious with phishing emails
   • Verify sender before clicking links
   • Never share sensitive documents
   • Be careful with unsolicited contacts

🖥️ SYSTEM SECURITY
   • Keep OS and applications updated
   • Use strong firewall protection
   • Disable unnecessary services
   • Run security audits regularly
   • Monitor system logs for anomalies

🔑 PASSWORD MANAGER BEST PRACTICES
   • Choose reputable password managers
   • Use strong master password
   • Enable encryption options
   • Keep manager software updated
   • Consider offline backup

⚠️ WARNING SIGNS
   • Unexpected password reset emails
   • Unusual account activity
   • Multiple failed login attempts
   • Unfamiliar connected devices
   • Strange emails asking for verification

📚 RESOURCES
   • NIST Password Guidelines
   • OWASP Security Best Practices
   • CIS Security Controls
   • Your organization's security policy
   • Cybersecurity training programs

╚═══════════════════════════════════════════════════════════════╝
        """
        print(tips)
        pause()
    
    def exit_app(self):
        """Menu option 6: Exit application."""
        print_section("GOODBYE")
        print_success("Thank you for using Password Strength Analyzer!")
        print_info("Remember: Strong passwords protect your data!")
        self.running = False
        app_logger.info("User requested exit")


def main():
    """Main entry point."""
    try:
        app = PasswordAnalyzerApp()
        app.run()
    except KeyboardInterrupt:
        print_warning("\n\nApplication interrupted by user")
        app_logger.info("Application interrupted by user")
        db.close()
        sys.exit(0)
    except Exception as e:
        print_error(f"Fatal error: {str(e)}")
        app_logger.critical(f"Fatal error: {str(e)}")
        db.close()
        sys.exit(1)


if __name__ == "__main__":
    main()
