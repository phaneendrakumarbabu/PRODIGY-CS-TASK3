# 🔐 Password Strength Checker

A comprehensive tool for evaluating password strength and providing detailed feedback to help users create secure passwords.

## Features

### ✅ Password Evaluation Criteria
- **Length**: Minimum 8 characters (longer is better)
- **Uppercase Letters**: Presence of A-Z characters
- **Lowercase Letters**: Presence of a-z characters  
- **Numbers**: Presence of 0-9 digits
- **Special Characters**: Presence of symbols (!@#$%^&* etc.)

### 📊 Scoring System
- **Weak**: 0-39 points
- **Medium**: 40-69 points  
- **Strong**: 70-100 points

### 🎯 Multiple Interfaces
- **Command Line**: Simple terminal interface
- **Web GUI**: Modern, responsive web interface
- **Desktop GUI**: Tkinter-based desktop application

## 🚀 Quick Start

### Web Interface (Recommended)
1. Open `index.html` in your web browser
2. Start typing your password
3. Get real-time feedback and suggestions

### Command Line Interface
```bash
python password_checker.py
```

### Desktop GUI
```bash
python gui_checker.py
```

## 📁 Project Structure

```
Password Complexity Checker/
├── password_checker.py      # Core password evaluation logic
├── gui_checker.py          # Tkinter desktop GUI
├── index.html              # Web interface
├── styles.css              # Web interface styling
├── script.js               # Web interface functionality
└── README.md               # This file
```

## 🔧 Technical Details

### Core Algorithm (`password_checker.py`)
The password strength checker uses a weighted scoring system:

- **Length (25 points)**: 
  - 8-11 chars: 15 points
  - 12-15 chars: 20 points
  - 16+ chars: 25 points

- **Character Types (20 points each)**:
  - Uppercase letters: 20 points
  - Lowercase letters: 20 points
  - Numbers: 20 points
  - Special characters: 15 points

### Web Interface Features
- **Real-time evaluation**: Instant feedback as you type
- **Visual strength indicator**: Color-coded progress bar
- **Detailed criteria breakdown**: Individual scores for each requirement
- **Smart suggestions**: Personalized improvement tips
- **Responsive design**: Works on desktop and mobile
- **Security-focused**: Runs entirely in your browser

### Desktop GUI Features
- **Native application**: No browser required
- **Professional interface**: Clean, organized layout
- **Progress visualization**: Visual strength indicator
- **Detailed analysis**: Comprehensive criteria evaluation
- **Cross-platform**: Works on Windows, macOS, and Linux

## 🛡️ Security Features

- **Local processing**: All password evaluation happens locally
- **No data transmission**: Passwords are never sent to servers
- **Privacy-focused**: No logging or storage of passwords
- **Open source**: Transparent code for security review

## 📱 Usage Examples

### Testing Different Password Types

**Weak Password**: `password`
- Score: 0/100
- Issues: Too short, no uppercase, no numbers, no special characters

**Medium Password**: `Password123`
- Score: 55/100  
- Issues: No special characters, could be longer

**Strong Password**: `MySecurePass123!`
- Score: 85/100
- Features: Good length, all character types included

## 🎨 Customization

### Modifying Scoring Weights
Edit the `criteria` dictionary in `password_checker.py`:

```python
self.criteria = {
    'length': {'min': 8, 'max': 128, 'weight': 25},
    'uppercase': {'weight': 20},
    'lowercase': {'weight': 20}, 
    'numbers': {'weight': 20},
    'special_chars': {'weight': 15}
}
```

### Adding New Criteria
Extend the evaluation logic by adding new check methods:

```python
def _check_custom_criterion(self, password):
    # Your custom logic here
    return score, feedback
```

## 🧪 Testing

### Command Line Testing
```bash
python password_checker.py
# Enter test passwords and see results
```

### Web Interface Testing
1. Open `index.html` in browser
2. Try these test passwords:
   - `weak` (should show weak)
   - `Password123` (should show medium)
   - `MySecurePass123!` (should show strong)

## 🔍 Troubleshooting

### Common Issues

**Web interface not working**:
- Ensure all files (`index.html`, `styles.css`, `script.js`) are in the same directory
- Check browser console for JavaScript errors
- Try refreshing the page

**Desktop GUI not starting**:
- Ensure Python and tkinter are installed
- Run `python -c "import tkinter"` to test tkinter installation
- Check for any error messages in terminal

**Command line interface issues**:
- Ensure Python 3.6+ is installed
- Check that `password_checker.py` is in the current directory

## 📈 Future Enhancements

- [ ] Password entropy calculation
- [ ] Common password dictionary checking
- [ ] Password generation suggestions
- [ ] Export results functionality
- [ ] Multi-language support
- [ ] Dark mode theme
- [ ] Password history tracking

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with Python, HTML, CSS, and JavaScript
- Uses modern web standards and responsive design
- Inspired by the need for better password security education

---

**🔒 Remember**: This tool helps evaluate password strength, but always follow your organization's specific password policies and security requirements. 