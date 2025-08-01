#!/usr/bin/env python3
"""
Test script for the Password Strength Checker
Demonstrates the functionality with various example passwords.
"""

from password_checker import PasswordStrengthChecker

def test_passwords():
    """Test the password checker with various example passwords."""
    
    checker = PasswordStrengthChecker()
    
    # Test passwords with expected results
    test_cases = [
        {
            'password': '',
            'description': 'Empty password'
        },
        {
            'password': 'weak',
            'description': 'Very weak password'
        },
        {
            'password': 'password',
            'description': 'Common weak password'
        },
        {
            'password': 'Password',
            'description': 'Password with uppercase'
        },
        {
            'password': 'Password123',
            'description': 'Password with uppercase and numbers'
        },
        {
            'password': 'MySecurePass123!',
            'description': 'Strong password example'
        },
        {
            'password': 'SuperSecurePassword2024!@#',
            'description': 'Very strong password'
        },
        {
            'password': '123456789',
            'description': 'Numbers only'
        },
        {
            'password': '!@#$%^&*()',
            'description': 'Special characters only'
        },
        {
            'password': 'ABCDEFGHIJKLMNOP',
            'description': 'Uppercase only, long'
        }
    ]
    
    print("🔐 Password Strength Checker - Test Results")
    print("=" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        password = test_case['password']
        description = test_case['description']
        
        print(f"\n{i}. {description}")
        print(f"   Password: {'*' * len(password) if password else '(empty)'}")
        
        result = checker.evaluate_password(password)
        
        print(f"   Score: {result['score']}/100")
        print(f"   Strength: {result['strength']}")
        
        # Show feedback
        if result['feedback']:
            print("   Feedback:")
            for feedback in result['feedback']:
                print(f"     • {feedback}")
        
        # Show suggestions
        suggestions = checker.get_suggestions(password)
        if suggestions:
            print("   Suggestions:")
            for suggestion in suggestions:
                print(f"     • {suggestion}")
        
        print("-" * 60)
    
    print("\n✅ Testing completed!")
    print("\n💡 Try the different interfaces:")
    print("   • Web interface: Open index.html in your browser")
    print("   • Desktop GUI: Run 'python gui_checker.py'")
    print("   • Command line: Run 'python password_checker.py'")

def demonstrate_scoring():
    """Demonstrate how the scoring system works."""
    
    checker = PasswordStrengthChecker()
    
    print("\n📊 Scoring System Demonstration")
    print("=" * 40)
    
    # Show how different criteria contribute to the score
    criteria_examples = [
        ("Length only", "abcdefgh"),
        ("Length + Lowercase", "abcdefgh"),
        ("Length + Lowercase + Uppercase", "abcDefgh"),
        ("Length + Lowercase + Uppercase + Numbers", "abcDefg8"),
        ("Length + Lowercase + Uppercase + Numbers + Special", "abcDefg8!"),
    ]
    
    for description, password in criteria_examples:
        result = checker.evaluate_password(password)
        print(f"\n{description}: '{password}'")
        print(f"Score: {result['score']}/100 - {result['strength']}")
        
        # Show detailed breakdown
        if 'details' in result:
            for criterion, data in result['details'].items():
                if criterion == 'length':
                    print(f"  {criterion.title()}: {data['score']} points ({data['value']} chars)")
                else:
                    status = "✓" if data.get('present', False) else "✗"
                    print(f"  {criterion.title()}: {data['score']} points {status}")

if __name__ == "__main__":
    print("🚀 Starting Password Strength Checker Tests...")
    
    # Run comprehensive tests
    test_passwords()
    
    # Demonstrate scoring system
    demonstrate_scoring()
    
    print("\n🎉 All tests completed successfully!")
    print("\nFor interactive testing:")
    print("• Web interface: Open index.html")
    print("• Desktop GUI: python gui_checker.py")
    print("• Command line: python password_checker.py") 