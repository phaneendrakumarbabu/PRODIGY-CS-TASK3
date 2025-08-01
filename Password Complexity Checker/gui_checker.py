import tkinter as tk
from tkinter import ttk, messagebox
import re
from password_checker import PasswordStrengthChecker

class PasswordStrengthGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # Initialize the password checker
        self.checker = PasswordStrengthChecker()
        
        # Configure style
        self.setup_styles()
        
        # Create the interface
        self.create_widgets()
        
        # Bind events
        self.password_var.trace('w', self.on_password_change)
        
    def setup_styles(self):
        """Configure ttk styles for better appearance."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        style.configure('Title.TLabel', font=('Arial', 16, 'bold'))
        style.configure('Score.TLabel', font=('Arial', 14, 'bold'))
        style.configure('Strength.TLabel', font=('Arial', 12, 'bold'))
        style.configure('Criterion.TLabel', font=('Arial', 10))
        
        # Configure frames
        style.configure('Main.TFrame', background='#f0f0f0')
        style.configure('Result.TFrame', background='white', relief='raised')
        
    def create_widgets(self):
        """Create all the widgets for the interface."""
        # Main container
        main_frame = ttk.Frame(self.root, style='Main.TFrame', padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(main_frame, text="🔐 Password Strength Checker", 
                               style='Title.TLabel')
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Password input section
        self.create_password_input(main_frame)
        
        # Results section
        self.create_results_section(main_frame)
        
        # Suggestions section
        self.create_suggestions_section(main_frame)
        
        # Info section
        self.create_info_section(main_frame)
        
    def create_password_input(self, parent):
        """Create the password input section."""
        input_frame = ttk.LabelFrame(parent, text="Enter Password", padding="10")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Password entry
        self.password_var = tk.StringVar()
        password_entry = ttk.Entry(input_frame, textvariable=self.password_var, 
                                 show="*", font=('Courier', 12), width=40)
        password_entry.grid(row=0, column=0, padx=(0, 10))
        
        # Show/hide password button
        self.show_password_var = tk.BooleanVar()
        show_check = ttk.Checkbutton(input_frame, text="Show Password", 
                                   variable=self.show_password_var,
                                   command=self.toggle_password_visibility)
        show_check.grid(row=0, column=1)
        
        # Bind show/hide functionality
        self.password_entry = password_entry
        
    def create_results_section(self, parent):
        """Create the results display section."""
        results_frame = ttk.LabelFrame(parent, text="Password Analysis", padding="10")
        results_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Score display
        score_frame = ttk.Frame(results_frame)
        score_frame.grid(row=0, column=0, columnspan=2, pady=(0, 15))
        
        self.score_label = ttk.Label(score_frame, text="Score: 0/100", style='Score.TLabel')
        self.score_label.grid(row=0, column=0)
        
        self.strength_label = ttk.Label(score_frame, text="Strength: Enter a password", 
                                       style='Strength.TLabel')
        self.strength_label.grid(row=1, column=0, pady=(5, 0))
        
        # Progress bar for strength
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(results_frame, variable=self.progress_var, 
                                          maximum=100, length=400)
        self.progress_bar.grid(row=1, column=0, columnspan=2, pady=(10, 15))
        
        # Criteria grid
        self.create_criteria_grid(results_frame)
        
    def create_criteria_grid(self, parent):
        """Create the criteria evaluation grid."""
        criteria_frame = ttk.Frame(parent)
        criteria_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        # Headers
        headers = ['Criterion', 'Status', 'Score']
        for i, header in enumerate(headers):
            ttk.Label(criteria_frame, text=header, font=('Arial', 10, 'bold')).grid(
                row=0, column=i, padx=5, pady=5)
        
        # Criteria rows
        self.criteria_labels = {}
        criteria_names = ['Length', 'Uppercase', 'Lowercase', 'Numbers', 'Special Characters']
        
        for i, name in enumerate(criteria_names, 1):
            # Criterion name
            ttk.Label(criteria_frame, text=name, style='Criterion.TLabel').grid(
                row=i, column=0, padx=5, pady=2, sticky=tk.W)
            
            # Status
            status_label = ttk.Label(criteria_frame, text="", width=10)
            status_label.grid(row=i, column=1, padx=5, pady=2)
            self.criteria_labels[f'{name.lower()}_status'] = status_label
            
            # Score
            score_label = ttk.Label(criteria_frame, text="0", width=8)
            score_label.grid(row=i, column=2, padx=5, pady=2)
            self.criteria_labels[f'{name.lower()}_score'] = score_label
            
    def create_suggestions_section(self, parent):
        """Create the suggestions section."""
        suggestions_frame = ttk.LabelFrame(parent, text="💡 Suggestions", padding="10")
        suggestions_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Suggestions text widget
        self.suggestions_text = tk.Text(suggestions_frame, height=6, width=70, 
                                      wrap=tk.WORD, font=('Arial', 9))
        self.suggestions_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Scrollbar for suggestions
        suggestions_scrollbar = ttk.Scrollbar(suggestions_frame, orient=tk.VERTICAL, 
                                           command=self.suggestions_text.yview)
        suggestions_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.suggestions_text.configure(yscrollcommand=suggestions_scrollbar.set)
        
    def create_info_section(self, parent):
        """Create the information section."""
        info_frame = ttk.LabelFrame(parent, text="ℹ️ How it works", padding="10")
        info_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        info_text = """
This tool evaluates your password based on:

• Length: Minimum 8 characters (longer is better)
• Character variety: Mix of uppercase, lowercase, numbers, and symbols
• Complexity: The more diverse your password, the stronger it is

🔒 Security Note: This tool runs locally. Your password is never sent to any server.
        """
        
        info_label = ttk.Label(info_frame, text=info_text, justify=tk.LEFT, 
                              font=('Arial', 9))
        info_label.grid(row=0, column=0, sticky=tk.W)
        
    def toggle_password_visibility(self):
        """Toggle password visibility."""
        if self.show_password_var.get():
            self.password_entry.configure(show="")
        else:
            self.password_entry.configure(show="*")
            
    def on_password_change(self, *args):
        """Handle password input changes."""
        password = self.password_var.get()
        
        if not password:
            self.clear_results()
            return
            
        # Evaluate password
        result = self.checker.evaluate_password(password)
        self.update_results(result)
        
    def update_results(self, result):
        """Update the results display."""
        # Update score and strength
        self.score_label.configure(text=f"Score: {result['score']}/100")
        self.strength_label.configure(text=f"Strength: {result['strength']}")
        
        # Update progress bar
        self.progress_var.set(result['score'])
        
        # Update progress bar color based on strength
        if result['strength'] == 'Weak':
            self.progress_bar.configure(style='Red.Horizontal.TProgressbar')
        elif result['strength'] == 'Medium':
            self.progress_bar.configure(style='Yellow.Horizontal.TProgressbar')
        else:
            self.progress_bar.configure(style='Green.Horizontal.TProgressbar')
        
        # Update criteria
        details = result['details']
        if 'length' in details:
            self.update_criterion('length', details['length'])
        if 'uppercase' in details:
            self.update_criterion('uppercase', details['uppercase'])
        if 'lowercase' in details:
            self.update_criterion('lowercase', details['lowercase'])
        if 'numbers' in details:
            self.update_criterion('numbers', details['numbers'])
        if 'special_chars' in details:
            self.update_criterion('special characters', details['special_chars'])
        
        # Update suggestions
        suggestions = self.checker.get_suggestions(self.password_var.get())
        self.suggestions_text.delete(1.0, tk.END)
        for suggestion in suggestions:
            self.suggestions_text.insert(tk.END, f"• {suggestion}\n")
            
    def update_criterion(self, name, criterion_data):
        """Update a specific criterion display."""
        status_label = self.criteria_labels.get(f'{name}_status')
        score_label = self.criteria_labels.get(f'{name}_score')
        
        if status_label and score_label:
            # Update status
            if criterion_data.get('present', False) or criterion_data.get('score', 0) > 0:
                status_label.configure(text="✓ PASS", foreground="green")
            else:
                status_label.configure(text="✗ FAIL", foreground="red")
            
            # Update score
            score_label.configure(text=str(criterion_data.get('score', 0)))
            
    def clear_results(self):
        """Clear all results."""
        self.score_label.configure(text="Score: 0/100")
        self.strength_label.configure(text="Strength: Enter a password")
        self.progress_var.set(0)
        
        # Clear criteria
        for label in self.criteria_labels.values():
            label.configure(text="")
            
        # Clear suggestions
        self.suggestions_text.delete(1.0, tk.END)


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = PasswordStrengthGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main() 