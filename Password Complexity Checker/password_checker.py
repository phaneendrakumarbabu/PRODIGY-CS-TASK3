import re
import math
from typing import Dict, List, Tuple

class PasswordStrengthChecker:
    """
    A comprehensive password strength checker that evaluates passwords
    based on multiple criteria and provides detailed feedback.
    """
    
    def __init__(self):
        self.criteria = {
            'length': {'min': 8, 'max': 128, 'weight': 25},
            'uppercase': {'weight': 20},
            'lowercase': {'weight': 20},
            'numbers': {'weight': 20},
            'special_chars': {'weight': 15}
        }
        
        # Special character patterns
        self.special_chars = r'[!@#$%^&*()_+\-=\[\]{};\':"\\|,.<>\/?`~]'
        
        # Common passwords list (expand as needed)
        self.common_passwords = set([
            'password', '123456', '123456789', '12345678', '12345', 'qwerty',
            'abc123', 'football', 'monkey', 'letmein', '111111', '1234', '1234567',
            'sunshine', 'iloveyou', 'admin', 'welcome', 'login', 'princess', 'dragon',
            'passw0rd', 'master', 'hello', 'freedom', 'whatever', 'qazwsx', 'trustno1'
        ])
        
    def evaluate_password(self, password: str, username: str = None) -> Dict:
        """
        Evaluate password strength and return detailed results.
        Optionally checks for username in password.
        
        Args:
            password (str): The password to evaluate
            
        Returns:
            Dict: Dictionary containing evaluation results
        """
        if not password:
            return {
                'score': 0,
                'strength': 'Empty',
                'feedback': ['Password cannot be empty'],
                'details': {}
            }
        
        details = {}
        feedback = []
        
        # Check length
        length_score, length_feedback = self._check_length(password)
        details['length'] = {
            'score': length_score,
            'value': len(password),
            'feedback': length_feedback
        }
        
        # Check character types
        uppercase_score, uppercase_feedback = self._check_uppercase(password)
        details['uppercase'] = {
            'score': uppercase_score,
            'present': bool(re.search(r'[A-Z]', password)),
            'feedback': uppercase_feedback
        }
        
        lowercase_score, lowercase_feedback = self._check_lowercase(password)
        details['lowercase'] = {
            'score': lowercase_score,
            'present': bool(re.search(r'[a-z]', password)),
            'feedback': lowercase_feedback
        }
        
        numbers_score, numbers_feedback = self._check_numbers(password)
        details['numbers'] = {
            'score': numbers_score,
            'present': bool(re.search(r'\d', password)),
            'feedback': numbers_feedback
        }
        
        special_score, special_feedback = self._check_special_chars(password)
        details['special_chars'] = {
            'score': special_score,
            'present': bool(re.search(self.special_chars, password)),
            'feedback': special_feedback
        }
        
        # Additional rule: repeated characters (3+ in a row)
        repeat_penalty, repeat_feedback = self._check_repeated_characters(password)
        details['repeats'] = {
            'score': -repeat_penalty,  # negative score for penalty
            'present': repeat_penalty > 0,
            'feedback': repeat_feedback
        }
        
        # Additional rule: sequential characters (e.g., abc, 123, qwerty)
        seq_penalty, seq_feedback = self._check_sequential_characters(password)
        details['sequences'] = {
            'score': -seq_penalty,
            'present': seq_penalty > 0,
            'feedback': seq_feedback
        }
        
        # Additional rule: common passwords
        common_penalty, common_feedback = self._check_common_password(password)
        details['common'] = {
            'score': -common_penalty,
            'present': common_penalty > 0,
            'feedback': common_feedback
        }
        
        # Additional rule: spaces in password
        space_penalty, space_feedback = self._check_spaces(password)
        details['spaces'] = {
            'score': -space_penalty,
            'present': space_penalty > 0,
            'feedback': space_feedback
        }
        
        # Additional rule: personal info (username) in password
        personal_penalty, personal_feedback = self._check_personal_info(password, username)
        details['personal'] = {
            'score': -personal_penalty,
            'present': personal_penalty > 0,
            'feedback': personal_feedback
        }
        
        # Additional rule: entropy calculation
        entropy_score, entropy_feedback = self._check_entropy(password)
        details['entropy'] = {
            'score': entropy_score,
            'value': self._calculate_entropy(password),
            'feedback': entropy_feedback
        }
        
        # Calculate total score (including penalties)
        total_score = sum(details[key]['score'] for key in details)
        
        # Determine strength level
        strength, strength_feedback = self._determine_strength(total_score)
        
        # Compile all feedback
        all_feedback = []
        for key in details:
            all_feedback.extend(details[key]['feedback'])
        all_feedback.extend(strength_feedback)
        
        return {
            'score': total_score,
            'strength': strength,
            'feedback': all_feedback,
            'details': details
        }
    
    def _check_length(self, password: str) -> Tuple[int, List[str]]:
        """Check password length and return score and feedback."""
        length = len(password)
        score = 0
        feedback = []
        
        if length < 8:
            feedback.append("Password is too short (minimum 8 characters)")
        elif length < 12:
            score = 15
            feedback.append("Password length is acceptable but could be longer")
        elif length < 16:
            score = 20
            feedback.append("Good password length")
        else:
            score = 25
            feedback.append("Excellent password length")
        
        return score, feedback
    
    def _check_uppercase(self, password: str) -> Tuple[int, List[str]]:
        """Check for uppercase letters and return score and feedback."""
        if re.search(r'[A-Z]', password):
            return 20, ["Contains uppercase letters"]
        else:
            return 0, ["Missing uppercase letters"]
    
    def _check_lowercase(self, password: str) -> Tuple[int, List[str]]:
        """Check for lowercase letters and return score and feedback."""
        if re.search(r'[a-z]', password):
            return 20, ["Contains lowercase letters"]
        else:
            return 0, ["Missing lowercase letters"]
    
    def _check_numbers(self, password: str) -> Tuple[int, List[str]]:
        """Check for numbers and return score and feedback."""
        if re.search(r'\d', password):
            return 20, ["Contains numbers"]
        else:
            return 0, ["Missing numbers"]
    
    def _check_special_chars(self, password: str) -> Tuple[int, List[str]]:
        """Check for special characters and return score and feedback."""
        if re.search(self.special_chars, password):
            return 15, ["Contains special characters"]
        else:
            return 0, ["Missing special characters"]
    
    def _check_repeated_characters(self, password: str) -> Tuple[int, List[str]]:
        """
        Penalize passwords with repeated characters (3 or more in a row).
        Returns (penalty, feedback).
        """
        penalty = 0
        feedback = []
        match = re.search(r'(.)\1{2,}', password)
        if match:
            penalty = 10
            feedback.append(f"Password contains repeated character: '{match.group(0)}'")
        return penalty, feedback
    
    def _check_sequential_characters(self, password: str) -> Tuple[int, List[str]]:
        """
        Penalize passwords with sequential characters (e.g., abc, 123, qwerty).
        Returns (penalty, feedback).
        """
        penalty = 0
        feedback = []
        # Check for ascending/descending sequences of length 3+
        lower = password.lower()
        sequences = [
            'abcdefghijklmnopqrstuvwxyz',
            'qwertyuiop', 'asdfghjkl', 'zxcvbnm',
            '0123456789'
        ]
        for seq in sequences:
            for i in range(len(seq) - 2):
                sub = seq[i:i+3]
                if sub in lower:
                    penalty = 10
                    feedback.append(f"Password contains sequential pattern: '{sub}'")
                    return penalty, feedback
                if sub[::-1] in lower:
                    penalty = 10
                    feedback.append(f"Password contains reversed sequential pattern: '{sub[::-1]}'")
                    return penalty, feedback
        return penalty, feedback
    
    def _check_common_password(self, password: str) -> Tuple[int, List[str]]:
        """
        Penalize if the password is a common password.
        Returns (penalty, feedback).
        """
        penalty = 0
        feedback = []
        if password.lower() in self.common_passwords:
            penalty = 20
            feedback.append("Password is too common and easily guessable")
        return penalty, feedback
    
    def _check_spaces(self, password: str) -> Tuple[int, List[str]]:
        """
        Penalize if the password contains spaces.
        Returns (penalty, feedback).
        """
        penalty = 0
        feedback = []
        if ' ' in password:
            penalty = 10
            feedback.append("Password contains spaces, which are not recommended")
        return penalty, feedback
    
    def _check_personal_info(self, password: str, username: str = None) -> Tuple[int, List[str]]:
        """
        Penalize if the password contains the username (case-insensitive).
        Returns (penalty, feedback).
        """
        penalty = 0
        feedback = []
        if username and username.strip():
            uname = username.strip().lower()
            if uname and uname in password.lower():
                penalty = 15
                feedback.append("Password contains your username, which is insecure")
        return penalty, feedback
    
    def _calculate_entropy(self, password: str) -> float:
        """
        Calculate password entropy (bits of randomness).
        Higher entropy = more random = stronger password.
        """
        if not password:
            return 0.0
        
        # Count character sets used
        char_sets = 0
        if re.search(r'[a-z]', password):
            char_sets += 26
        if re.search(r'[A-Z]', password):
            char_sets += 26
        if re.search(r'\d', password):
            char_sets += 10
        if re.search(self.special_chars, password):
            char_sets += 32  # Approximate number of common special chars
        
        if char_sets == 0:
            return 0.0
        
        # Calculate entropy: log2(char_sets^length)
        entropy = math.log2(char_sets ** len(password))
        return round(entropy, 2)
    
    def _check_entropy(self, password: str) -> Tuple[int, List[str]]:
        """
        Check password entropy and provide feedback.
        Returns (score, feedback).
        """
        entropy = self._calculate_entropy(password)
        score = 0
        feedback = []
        
        if entropy < 30:
            score = 0
            feedback.append(f"Low entropy ({entropy} bits): Password is too predictable")
        elif entropy < 50:
            score = 10
            feedback.append(f"Moderate entropy ({entropy} bits): Password could be more random")
        elif entropy < 70:
            score = 15
            feedback.append(f"Good entropy ({entropy} bits): Password is reasonably random")
        else:
            score = 20
            feedback.append(f"Excellent entropy ({entropy} bits): Password is very random")
        
        return score, feedback
    
    def _determine_strength(self, score: int) -> Tuple[str, List[str]]:
        """Determine password strength based on total score."""
        if score < 40:
            return "Weak", ["Password needs significant improvement"]
        elif score < 70:
            return "Medium", ["Password is moderately strong"]
        else:
            return "Strong", ["Password is strong and secure"]
    
    def get_suggestions(self, password: str, username: str = None) -> List[str]:
        """Get suggestions for improving password strength."""
        suggestions = []
        
        if len(password) < 8:
            suggestions.append("Make your password at least 8 characters long")
        
        if not re.search(r'[A-Z]', password):
            suggestions.append("Add uppercase letters (A-Z)")
        
        if not re.search(r'[a-z]', password):
            suggestions.append("Add lowercase letters (a-z)")
        
        if not re.search(r'\d', password):
            suggestions.append("Add numbers (0-9)")
        
        if not re.search(self.special_chars, password):
            suggestions.append("Add special characters (!@#$%^&* etc.)")
        
        # Check for repeated characters
        if re.search(r'(.)\1{2,}', password):
            suggestions.append("Avoid repeated characters (e.g., 'aaa', '111')")
        
        # Check for sequential patterns
        lower = password.lower()
        sequences = ['abcdefghijklmnopqrstuvwxyz', 'qwertyuiop', 'asdfghjkl', 'zxcvbnm', '0123456789']
        for seq in sequences:
            for i in range(len(seq) - 2):
                sub = seq[i:i+3]
                if sub in lower or sub[::-1] in lower:
                    suggestions.append("Avoid sequential patterns (e.g., 'abc', '123', 'qwe')")
                    break
            else:
                continue
            break
        
        # Check for common passwords
        if password.lower() in self.common_passwords:
            suggestions.append("Choose a unique password, not a common one")
        
        # Check for spaces
        if ' ' in password:
            suggestions.append("Remove spaces from your password")
        
        # Check for personal info
        if username and username.strip():
            uname = username.strip().lower()
            if uname and uname in password.lower():
                suggestions.append("Don't include your username in your password")
        
        # Check entropy
        entropy = self._calculate_entropy(password)
        if entropy < 30:
            suggestions.append("Make your password more random and unpredictable")
        elif entropy < 50:
            suggestions.append("Consider using a password generator for better randomness")
        
        if len(suggestions) == 0:
            suggestions.append("Your password is already strong!")
        
        return suggestions


def main():
    """Command-line interface for the password checker."""
    checker = PasswordStrengthChecker()
    
    print("=== Enhanced Password Strength Checker ===")
    print("New features: Repeated chars, sequences, common passwords, spaces, personal info, entropy")
    print("Enter 'quit' to exit\n")
    
    while True:
        password = input("Enter password to check: ")
        
        if password.lower() == 'quit':
            print("Goodbye!")
            break
        
        username = input("Enter username (optional, press Enter to skip): ").strip()
        if not username:
            username = None
        
        result = checker.evaluate_password(password, username)
        
        print(f"\nPassword Strength: {result['strength']}")
        print(f"Score: {result['score']}/100")
        
        # Show entropy if available
        if 'entropy' in result['details']:
            entropy = result['details']['entropy']['value']
            print(f"Entropy: {entropy} bits")
        
        print("\nFeedback:")
        for feedback in result['feedback']:
            print(f"  • {feedback}")
        
        print("\nSuggestions:")
        suggestions = checker.get_suggestions(password, username)
        for suggestion in suggestions:
            print(f"  • {suggestion}")
        
        print("\n" + "="*50 + "\n")


if __name__ == "__main__":
    main() 