"""
Password Analyzer Module for Password Strength Analyzer
Performs comprehensive password strength analysis and security evaluation.
"""

import re
import math
import string
from logger import app_logger

class PasswordAnalyzer:
    """
    Comprehensive password analyzer that evaluates password strength,
    calculates entropy, and identifies security issues.
    """
    
    # Common weak password patterns
    WEAK_PATTERNS = [
        r'123',
        r'abc',
        r'password',
        r'qwerty',
        r'admin',
        r'letmein',
        r'welcome',
        r'monkey',
        r'dragon',
        r'1111',
        r'2222',
        r'0000',
        r'aaaa',
        r'1234',
        r'12345',
    ]
    
    def __init__(self):
        """Initialize the password analyzer."""
        self.password = None
        self.analysis_result = {}
    
    def analyze(self, password):
        """
        Perform comprehensive password analysis.
        
        Args:
            password (str): Password to analyze
            
        Returns:
            dict: Analysis results
        """
        self.password = password
        app_logger.info(f"Starting password analysis for password of length: {len(password)}")
        
        self.analysis_result = {
            'password': password,
            'length': len(password),
            'length_score': self._calculate_length_score(),
            'has_uppercase': self._has_uppercase(),
            'has_lowercase': self._has_lowercase(),
            'has_numbers': self._has_numbers(),
            'has_special': self._has_special_chars(),
            'repeated_chars': self._check_repeated_chars(),
            'weak_patterns': self._check_weak_patterns(),
            'entropy': self._calculate_entropy(),
            'strength': self._determine_strength(),
            'overall_score': 0,
            'recommendations': self._get_recommendations()
        }
        
        # Calculate overall score
        self.analysis_result['overall_score'] = self._calculate_overall_score()
        
        app_logger.info(f"Password analysis complete. Strength: {self.analysis_result['strength']}, Score: {self.analysis_result['overall_score']}")
        return self.analysis_result
    
    def _calculate_length_score(self):
        """
        Calculate score based on password length.
        
        Returns:
            int: Length score (0-25)
        """
        length = len(self.password)
        if length < 6:
            return 0
        elif length < 8:
            return 5
        elif length < 12:
            return 15
        elif length < 16:
            return 20
        else:
            return 25
    
    def _has_uppercase(self):
        """
        Check if password contains uppercase letters.
        
        Returns:
            bool: True if contains uppercase
        """
        return bool(re.search(r'[A-Z]', self.password))
    
    def _has_lowercase(self):
        """
        Check if password contains lowercase letters.
        
        Returns:
            bool: True if contains lowercase
        """
        return bool(re.search(r'[a-z]', self.password))
    
    def _has_numbers(self):
        """
        Check if password contains numbers.
        
        Returns:
            bool: True if contains numbers
        """
        return bool(re.search(r'\d', self.password))
    
    def _has_special_chars(self):
        """
        Check if password contains special characters.
        
        Returns:
            bool: True if contains special characters
        """
        special_chars = r'!@#$%^&*()_+-=[]{}|;:,.<>?/~`'
        return bool(re.search(f'[{re.escape(special_chars)}]', self.password))
    
    def _check_repeated_chars(self):
        """
        Check for repeated consecutive characters.
        
        Returns:
            list: List of repeated character patterns found
        """
        repeated = []
        for char in string.ascii_letters + string.digits:
            if char * 3 in self.password.lower():
                repeated.append(char * 3)
        return repeated
    
    def _check_weak_patterns(self):
        """
        Check if password contains weak patterns.
        
        Returns:
            list: List of weak patterns found
        """
        password_lower = self.password.lower()
        found_patterns = []
        for pattern in self.WEAK_PATTERNS:
            if pattern in password_lower:
                found_patterns.append(pattern)
        return found_patterns
    
    def _calculate_entropy(self):
        """
        Calculate password entropy in bits.
        
        Entropy = log2(pool_size ^ length)
        where pool_size is the number of possible characters
        
        Returns:
            float: Entropy in bits
        """
        pool_size = 0
        
        if self._has_lowercase():
            pool_size += 26
        if self._has_uppercase():
            pool_size += 26
        if self._has_numbers():
            pool_size += 10
        if self._has_special_chars():
            pool_size += 32
        
        if pool_size == 0:
            return 0
        
        # Calculate entropy: log2(pool_size^length)
        entropy = len(self.password) * math.log2(pool_size)
        return round(entropy, 2)
    
    def _determine_strength(self):
        """
        Determine overall password strength.
        
        Returns:
            str: Strength level (Weak, Medium, Strong)
        """
        score = self._calculate_overall_score()
        
        if score < 40:
            return "Weak"
        elif score < 70:
            return "Medium"
        else:
            return "Strong"
    
    def _calculate_overall_score(self):
        """
        Calculate overall password strength score.
        
        Returns:
            int: Overall score (0-100)
        """
        score = 0
        
        # Length score (0-25)
        score += self._calculate_length_score()
        
        # Character diversity (0-25)
        diversity_count = sum([
            self._has_uppercase(),
            self._has_lowercase(),
            self._has_numbers(),
            self._has_special_chars()
        ])
        score += diversity_count * 6
        
        # Entropy bonus (0-25)
        entropy = self._calculate_entropy()
        entropy_score = min(25, int(entropy / 2))
        score += entropy_score
        
        # Penalties
        if self._check_repeated_chars():
            score -= 10
        
        if self._check_weak_patterns():
            score -= 15
        
        # Ensure score is within 0-100
        return max(0, min(100, score))
    
    def _get_recommendations(self):
        """
        Get recommendations to improve password strength.
        
        Returns:
            list: List of recommendations
        """
        recommendations = []
        
        # Length recommendations
        if len(self.password) < 12:
            recommendations.append("Increase password length to at least 12 characters")
        
        # Character diversity recommendations
        if not self._has_uppercase():
            recommendations.append("Add uppercase letters (A-Z)")
        
        if not self._has_lowercase():
            recommendations.append("Add lowercase letters (a-z)")
        
        if not self._has_numbers():
            recommendations.append("Add numbers (0-9)")
        
        if not self._has_special_chars():
            recommendations.append("Add special characters (!@#$%^&*)")
        
        # Pattern recommendations
        if self._check_repeated_chars():
            recommendations.append("Avoid repeating characters (e.g., 'aaa', '111')")
        
        if self._check_weak_patterns():
            recommendations.append("Avoid common weak patterns")
        
        # Entropy recommendations
        if self._calculate_entropy() < 40:
            recommendations.append("Increase entropy by using more diverse character types")
        
        return recommendations if recommendations else ["Password is strong! No recommendations."]
    
    def get_hash_display(self, password_hash):
        """
        Format hash for display.
        
        Args:
            password_hash (str): SHA-256 hash
            
        Returns:
            str: Formatted hash
        """
        return f"{password_hash[:32]}...{password_hash[-8:]}"
    
    def get_detailed_report(self):
        """
        Generate detailed analysis report.
        
        Returns:
            str: Formatted report
        """
        if not self.analysis_result:
            return "No analysis performed yet."
        
        report = f"""
╔════════════════════════════════════════════════════════════╗
║          PASSWORD STRENGTH ANALYSIS REPORT                 ║
╚════════════════════════════════════════════════════════════╝

PASSWORD LENGTH:              {self.analysis_result['length']} characters
OVERALL STRENGTH:            {self.analysis_result['strength']}
OVERALL SCORE:               {self.analysis_result['overall_score']}/100

CHARACTER COMPOSITION:
  ├─ Uppercase Letters (A-Z): {self._format_check(self.analysis_result['has_uppercase'])}
  ├─ Lowercase Letters (a-z): {self._format_check(self.analysis_result['has_lowercase'])}
  ├─ Numbers (0-9):           {self._format_check(self.analysis_result['has_numbers'])}
  └─ Special Characters:      {self._format_check(self.analysis_result['has_special'])}

PASSWORD ENTROPY:            {self.analysis_result['entropy']} bits
ENTROPY STRENGTH:            {self._entropy_strength(self.analysis_result['entropy'])}

SECURITY ISSUES:
  ├─ Repeated Characters:     {self._format_issues(self.analysis_result['repeated_chars'])}
  └─ Weak Patterns:           {self._format_issues(self.analysis_result['weak_patterns'])}

RECOMMENDATIONS:
"""
        for i, rec in enumerate(self.analysis_result['recommendations'], 1):
            report += f"  {i}. {rec}\n"
        
        report += "\n╚════════════════════════════════════════════════════════════╝\n"
        return report
    
    def _format_check(self, condition):
        """Format check result with symbol."""
        return "✓ Yes" if condition else "✗ No"
    
    def _format_issues(self, issues_list):
        """Format issues list."""
        if not issues_list:
            return "None detected ✓"
        return ", ".join(issues_list)
    
    def _entropy_strength(self, entropy):
        """
        Determine entropy strength level.
        
        Returns:
            str: Strength level based on entropy
        """
        if entropy < 30:
            return "Very Weak"
        elif entropy < 50:
            return "Weak"
        elif entropy < 70:
            return "Medium"
        elif entropy < 90:
            return "Strong"
        else:
            return "Very Strong"


# Global analyzer instance
analyzer = PasswordAnalyzer()
