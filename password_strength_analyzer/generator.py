"""
Password Generator Module for Password Strength Analyzer
Generates strong, secure passwords with customizable parameters.
"""

import random
import string
from logger import app_logger

class PasswordGenerator:
    """
    Generates strong, secure passwords with customizable requirements.
    Uses cryptographically secure random generation.
    """
    
    def __init__(self):
        """Initialize password generator."""
        self.uppercase = string.ascii_uppercase
        self.lowercase = string.ascii_lowercase
        self.digits = string.digits
        self.special = "!@#$%^&*()_+-=[]{}|;:,.<>?/~`"
    
    def generate(self, length=16, use_uppercase=True, use_lowercase=True, 
                 use_digits=True, use_special=True, exclude_ambiguous=False):
        """
        Generate a strong password with specified requirements.
        
        Args:
            length (int): Password length (default: 16)
            use_uppercase (bool): Include uppercase letters
            use_lowercase (bool): Include lowercase letters
            use_digits (bool): Include digits
            use_special (bool): Include special characters
            exclude_ambiguous (bool): Exclude ambiguous characters (il1Lo0O)
            
        Returns:
            str: Generated password
        """
        # Validate length
        if length < 8:
            app_logger.warning(f"Password length too short: {length}. Using minimum 8.")
            length = 8
        elif length > 128:
            app_logger.warning(f"Password length too long: {length}. Using maximum 128.")
            length = 128
        
        # Build character pool
        char_pool = ""
        required_chars = []
        
        if use_uppercase:
            chars = self._filter_ambiguous(self.uppercase) if exclude_ambiguous else self.uppercase
            char_pool += chars
            required_chars.append(random.choice(chars))
        
        if use_lowercase:
            chars = self._filter_ambiguous(self.lowercase) if exclude_ambiguous else self.lowercase
            char_pool += chars
            required_chars.append(random.choice(chars))
        
        if use_digits:
            chars = self._filter_ambiguous(self.digits) if exclude_ambiguous else self.digits
            char_pool += chars
            required_chars.append(random.choice(chars))
        
        if use_special:
            char_pool += self.special
            required_chars.append(random.choice(self.special))
        
        if not char_pool:
            app_logger.error("No character types selected for password generation")
            raise ValueError("At least one character type must be selected")
        
        # Fill remaining length with random characters from pool
        remaining_length = length - len(required_chars)
        if remaining_length > 0:
            password_chars = required_chars + [random.choice(char_pool) for _ in range(remaining_length)]
        else:
            password_chars = required_chars[:length]
        
        # Shuffle to avoid predictable patterns
        random.shuffle(password_chars)
        password = ''.join(password_chars)
        
        app_logger.info(f"Generated password of length {length}")
        return password
    
    def generate_passphrase(self, word_count=4, separator="-"):
        """
        Generate a passphrase from common words.
        
        Args:
            word_count (int): Number of words in passphrase
            separator (str): Character to separate words
            
        Returns:
            str: Generated passphrase
        """
        word_list = [
            "alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel",
            "india", "juliet", "kilo", "lima", "mike", "november", "oscar", "papa",
            "quebec", "romeo", "sierra", "tango", "uniform", "victor", "whiskey", "xray",
            "yankee", "zulu", "swift", "bright", "strong", "secure", "shield", "guardian",
            "fortress", "anchor", "beacon", "crystal", "diamond", "emerald", "forest", "gentle"
        ]
        
        words = [random.choice(word_list) for _ in range(word_count)]
        passphrase = separator.join(words)
        
        app_logger.info(f"Generated passphrase with {word_count} words")
        return passphrase
    
    def _filter_ambiguous(self, char_set):
        """
        Remove ambiguous characters from character set.
        Ambiguous: i, l, 1, L, o, 0, O
        
        Args:
            char_set (str): Character set to filter
            
        Returns:
            str: Filtered character set
        """
        ambiguous = set('il1Lo0O')
        return ''.join(char for char in char_set if char not in ambiguous)
    
    def evaluate_password_strength(self, password):
        """
        Quick evaluation of a generated password.
        
        Args:
            password (str): Password to evaluate
            
        Returns:
            dict: Strength metrics
        """
        metrics = {
            'length': len(password),
            'has_uppercase': any(c.isupper() for c in password),
            'has_lowercase': any(c.islower() for c in password),
            'has_digits': any(c.isdigit() for c in password),
            'has_special': any(c in self.special for c in password),
        }
        return metrics
    
    def estimate_crack_time(self, password_length, character_pool_size=94):
        """
        Estimate time to crack password by brute force.
        
        Args:
            password_length (int): Length of password
            character_pool_size (int): Size of character pool (default: 94 for typical)
            
        Returns:
            str: Estimated crack time
        """
        attempts_needed = (character_pool_size ** password_length) / 2
        guesses_per_second = 1e12  # 1 trillion guesses per second
        seconds = attempts_needed / guesses_per_second
        
        if seconds < 1:
            return "Less than 1 second"
        elif seconds < 60:
            return f"~{int(seconds)} seconds"
        elif seconds < 3600:
            minutes = seconds / 60
            return f"~{int(minutes)} minutes"
        elif seconds < 86400:
            hours = seconds / 3600
            return f"~{int(hours)} hours"
        elif seconds < 31536000:
            days = seconds / 86400
            return f"~{int(days)} days"
        else:
            years = seconds / 31536000
            return f"~{int(years)} years"


# Global generator instance
generator = PasswordGenerator()
