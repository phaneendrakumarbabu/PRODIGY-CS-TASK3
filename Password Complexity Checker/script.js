class PasswordStrengthChecker {
    constructor() {
        this.specialChars = /[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?`~]/;
        this.initializeElements();
        this.setupEventListeners();
    }

    initializeElements() {
        this.passwordInput = document.getElementById('password');
        this.toggleBtn = document.getElementById('togglePassword');
        this.resultsSection = document.getElementById('results');
        this.strengthFill = document.getElementById('strengthFill');
        this.strengthText = document.getElementById('strengthText');
        this.scoreValue = document.getElementById('scoreValue');
        
        // Criteria elements
        this.lengthCriterion = document.getElementById('lengthCriterion');
        this.uppercaseCriterion = document.getElementById('uppercaseCriterion');
        this.lowercaseCriterion = document.getElementById('lowercaseCriterion');
        this.numbersCriterion = document.getElementById('numbersCriterion');
        this.specialCriterion = document.getElementById('specialCriterion');
        
        // Status elements
        this.lengthStatus = document.getElementById('lengthStatus');
        this.uppercaseStatus = document.getElementById('uppercaseStatus');
        this.lowercaseStatus = document.getElementById('lowercaseStatus');
        this.numbersStatus = document.getElementById('numbersStatus');
        this.specialStatus = document.getElementById('specialStatus');
        
        // Text elements
        this.lengthText = document.getElementById('lengthText');
        this.uppercaseText = document.getElementById('uppercaseText');
        this.lowercaseText = document.getElementById('lowercaseText');
        this.numbersText = document.getElementById('numbersText');
        this.specialText = document.getElementById('specialText');
        
        // Suggestions
        this.suggestionsList = document.getElementById('suggestionsList');
    }

    setupEventListeners() {
        this.passwordInput.addEventListener('input', () => {
            this.evaluatePassword();
        });

        this.toggleBtn.addEventListener('click', () => {
            this.togglePasswordVisibility();
        });

        // Add some example passwords for testing
        this.addExamplePasswords();
    }

    togglePasswordVisibility() {
        const type = this.passwordInput.type === 'password' ? 'text' : 'password';
        this.passwordInput.type = type;
        this.toggleBtn.textContent = type === 'password' ? '👁️' : '🙈';
    }

    evaluatePassword() {
        const password = this.passwordInput.value;
        
        if (!password) {
            this.hideResults();
            return;
        }

        const result = this.calculateStrength(password);
        this.updateUI(result);
        this.showResults();
    }

    calculateStrength(password) {
        const criteria = {
            length: this.checkLength(password),
            uppercase: this.checkUppercase(password),
            lowercase: this.checkLowercase(password),
            numbers: this.checkNumbers(password),
            special: this.checkSpecialChars(password)
        };

        const totalScore = Object.values(criteria).reduce((sum, criterion) => sum + criterion.score, 0);
        const strength = this.determineStrength(totalScore);
        const suggestions = this.getSuggestions(password);

        return {
            score: totalScore,
            strength: strength,
            criteria: criteria,
            suggestions: suggestions
        };
    }

    checkLength(password) {
        const length = password.length;
        let score = 0;
        let feedback = '';

        if (length < 8) {
            feedback = `Too short (${length}/8 characters)`;
        } else if (length < 12) {
            score = 15;
            feedback = `Acceptable (${length} characters)`;
        } else if (length < 16) {
            score = 20;
            feedback = `Good (${length} characters)`;
        } else {
            score = 25;
            feedback = `Excellent (${length} characters)`;
        }

        return {
            score: score,
            passed: length >= 8,
            feedback: feedback
        };
    }

    checkUppercase(password) {
        const hasUppercase = /[A-Z]/.test(password);
        return {
            score: hasUppercase ? 20 : 0,
            passed: hasUppercase,
            feedback: hasUppercase ? 'Contains uppercase letters' : 'Missing uppercase letters'
        };
    }

    checkLowercase(password) {
        const hasLowercase = /[a-z]/.test(password);
        return {
            score: hasLowercase ? 20 : 0,
            passed: hasLowercase,
            feedback: hasLowercase ? 'Contains lowercase letters' : 'Missing lowercase letters'
        };
    }

    checkNumbers(password) {
        const hasNumbers = /\d/.test(password);
        return {
            score: hasNumbers ? 20 : 0,
            passed: hasNumbers,
            feedback: hasNumbers ? 'Contains numbers' : 'Missing numbers'
        };
    }

    checkSpecialChars(password) {
        const hasSpecial = this.specialChars.test(password);
        return {
            score: hasSpecial ? 15 : 0,
            passed: hasSpecial,
            feedback: hasSpecial ? 'Contains special characters' : 'Missing special characters'
        };
    }

    determineStrength(score) {
        if (score < 40) return 'Weak';
        if (score < 70) return 'Medium';
        return 'Strong';
    }

    getSuggestions(password) {
        const suggestions = [];

        if (password.length < 8) {
            suggestions.push('Make your password at least 8 characters long');
        }

        if (!/[A-Z]/.test(password)) {
            suggestions.push('Add uppercase letters (A-Z)');
        }

        if (!/[a-z]/.test(password)) {
            suggestions.push('Add lowercase letters (a-z)');
        }

        if (!/\d/.test(password)) {
            suggestions.push('Add numbers (0-9)');
        }

        if (!this.specialChars.test(password)) {
            suggestions.push('Add special characters (!@#$%^&* etc.)');
        }

        if (suggestions.length === 0) {
            suggestions.push('Your password is already strong!');
        }

        return suggestions;
    }

    updateUI(result) {
        // Update score
        this.scoreValue.textContent = result.score;

        // Update strength indicator
        this.updateStrengthIndicator(result.strength, result.score);

        // Update criteria
        this.updateCriterion(this.lengthCriterion, this.lengthStatus, this.lengthText, 
                           result.criteria.length, '📏');
        this.updateCriterion(this.uppercaseCriterion, this.uppercaseStatus, this.uppercaseText, 
                           result.criteria.uppercase, '🔠');
        this.updateCriterion(this.lowercaseCriterion, this.lowercaseStatus, this.lowercaseText, 
                           result.criteria.lowercase, '🔡');
        this.updateCriterion(this.numbersCriterion, this.numbersStatus, this.numbersText, 
                           result.criteria.numbers, '🔢');
        this.updateCriterion(this.specialCriterion, this.specialStatus, this.specialText, 
                           result.criteria.special, '⚡');

        // Update suggestions
        this.updateSuggestions(result.suggestions);
    }

    updateStrengthIndicator(strength, score) {
        // Remove existing classes
        this.strengthFill.className = 'strength-fill';
        
        // Add appropriate class and text
        if (strength === 'Weak') {
            this.strengthFill.classList.add('weak');
            this.strengthText.textContent = 'Weak Password';
        } else if (strength === 'Medium') {
            this.strengthFill.classList.add('medium');
            this.strengthText.textContent = 'Medium Strength';
        } else {
            this.strengthFill.classList.add('strong');
            this.strengthText.textContent = 'Strong Password';
        }
    }

    updateCriterion(criterionElement, statusElement, textElement, criterion, icon) {
        const isPassed = criterion.passed;
        
        // Update criterion styling
        criterionElement.className = 'criterion';
        if (isPassed) {
            criterionElement.classList.add('pass');
        } else {
            criterionElement.classList.add('fail');
        }

        // Update status indicator
        statusElement.className = 'criterion-status';
        if (isPassed) {
            statusElement.classList.add('pass');
            statusElement.textContent = '✓';
        } else {
            statusElement.classList.add('fail');
            statusElement.textContent = '✗';
        }

        // Update text
        textElement.textContent = criterion.feedback;
    }

    updateSuggestions(suggestions) {
        this.suggestionsList.innerHTML = '';
        suggestions.forEach(suggestion => {
            const li = document.createElement('li');
            li.textContent = suggestion;
            this.suggestionsList.appendChild(li);
        });
    }

    showResults() {
        this.resultsSection.style.display = 'block';
        this.resultsSection.style.animation = 'fadeIn 0.3s ease-in';
    }

    hideResults() {
        this.resultsSection.style.display = 'none';
    }

    addExamplePasswords() {
        // Add some helpful examples in the placeholder
        const examples = [
            'Try: MySecurePass123!',
            'Try: P@ssw0rd2024!',
            'Try: Str0ngP@ss!'
        ];
        
        let currentExample = 0;
        setInterval(() => {
            if (!this.passwordInput.value) {
                this.passwordInput.placeholder = examples[currentExample];
                currentExample = (currentExample + 1) % examples.length;
            }
        }, 3000);
    }
}

// Initialize the password checker when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new PasswordStrengthChecker();
});

// Add CSS animation for fade in
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
`;
document.head.appendChild(style); 