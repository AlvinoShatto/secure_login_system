# Password Strength Analyzer - Complete Setup & Execution Guide

## 🚀 Quick Start (5 minutes)

### 1. Install Dependencies
```bash
cd password_strength_analyzer
pip install -r requirements.txt
```

### 2. Run Application
```bash
python main.py
```

### 3. Done! 🎉
The application will start with the interactive menu.

---

## 📋 Step-by-Step Installation Guide

### Prerequisites Check
```bash
# Check Python version (must be 3.8+)
python --version

# Check pip is installed
pip --version
```

### Full Installation Steps

#### Step 1: Navigate to Project Directory
```bash
cd password_strength_analyzer
```

#### Step 2: Create Virtual Environment (Recommended)
```powershell
# Windows PowerShell
python -m venv venv
venv\Scripts\activate

# Windows CMD
python -m venv venv
venv\Scripts\activate.bat

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Requirements
```bash
pip install -r requirements.txt
```

Expected output:
```
Collecting colorama==0.4.6
  Downloading colorama-0.4.6-py2.py3-none-any.whl (25 kB)
Installing collected packages: colorama
Successfully installed colorama-0.4.6
```

#### Step 4: Verify Installation
```bash
python -c "import colorama; print('Installation successful!')"
```

---

## 🎮 Running the Application

### Method 1: Direct Execution
```bash
python main.py
```

### Method 2: With Python Launcher (Windows)
```bash
py main.py
```

### Method 3: In VS Code
1. Open project in VS Code: `code .`
2. Press `F5` to run (with debugging)
3. Or `Ctrl+F5` to run without debugging

### Method 4: Interactive Python Shell
```python
from main import PasswordAnalyzerApp

app = PasswordAnalyzerApp()
app.run()
```

---

## 📖 Using the Application

### Main Menu Options

```
╔════════════════════════════════════════════════════════╗
║                                                        ║
║      PASSWORD STRENGTH ANALYZER                       ║
║      Cybersecurity Password Evaluation Tool           ║
║                                                        ║
║      Version 1.0.0                                    ║
║      Professional Security Assessment                ║
║                                                        ║
╚════════════════════════════════════════════════════════╝

═══════════════════════════════════════════
          MAIN MENU
═══════════════════════════════════════════

1. Analyze Password
2. View Password Rules
3. Check Password Reuse
4. Generate Strong Password
5. View Security Tips
6. Exit
```

### Option 1: Analyze Password

**Input:** Enter any password

**Output Example:**
```
PASSWORD LENGTH:              11 characters
OVERALL STRENGTH:            Weak
OVERALL SCORE:               37/100

CHARACTER COMPOSITION:
  ├─ Uppercase Letters (A-Z): ✗ No
  ├─ Lowercase Letters (a-z): ✓ Yes
  ├─ Numbers (0-9):           ✓ Yes
  └─ Special Characters:      ✗ No

PASSWORD ENTROPY:            56.87 bits
ENTROPY STRENGTH:            Medium

SECURITY ISSUES:
  ├─ Repeated Characters:     None detected ✓
  └─ Weak Patterns:           password, 123

RECOMMENDATIONS:
  1. Increase password length to at least 12 characters
  2. Add uppercase letters (A-Z)
  3. Add special characters (!@#$%^&*)
  4. Avoid common weak patterns

SHA-256 Hash (Partial): ef92b778bafe771e89245b89ecbc08a4...4473e94f
```

### Option 2: View Password Rules

Displays comprehensive security guidelines:
- Length requirements
- Character diversity
- Patterns to avoid
- Best practices
- Security levels

### Option 3: Check Password Reuse

**Input:** Enter password to check

**Output:**
```
✗ This password HAS been used before!
Recommendation: Generate a new strong password instead
```

or

```
✓ This password is NEW (not in reuse history)
✓ Safe to use this password
```

### Option 4: Generate Strong Password

**Input:** Select desired password length (8-128 characters)

**Output:**
```
┌────────────────────────────────────────┐
│ Lai+>-t)E%@T87|F<M6`                   │
└────────────────────────────────────────┘

Strength: Strong ●●●●○
Score: 74/100

Entropy: 131.09 bits
Character Diversity: ✓ Excellent
Estimated Crack Time: ~45996042797352525824 years
```

### Option 5: View Security Tips

Displays professional cybersecurity guidelines covering:
- Password security practices
- Account protection
- Data security
- Personal information protection
- System security
- Password manager best practices

### Option 6: Exit

Closes the application gracefully.

---

## 📂 Project File Descriptions

### main.py (14 KB)
Entry point of the application. Contains:
- `PasswordAnalyzerApp` class managing CLI interface
- Menu system implementation
- User interaction handling
- Main application loop

**Key Functions:**
- `run()` - Main application loop
- `analyze_password()` - Password analysis menu
- `generate_password()` - Password generation
- `view_password_rules()` - Security guidelines
- `view_security_tips()` - Cybersecurity tips

### analyzer.py (11.7 KB)
Password strength analysis engine. Contains:
- `PasswordAnalyzer` class for comprehensive analysis
- Entropy calculation algorithms
- Pattern detection
- Strength scoring system

**Key Methods:**
- `analyze()` - Complete password analysis
- `_calculate_entropy()` - Shannon entropy calculation
- `_check_weak_patterns()` - Detects dictionary words
- `_determine_strength()` - Assigns strength level
- `get_detailed_report()` - Formatted report generation

### generator.py (6.7 KB)
Secure password generation. Contains:
- `PasswordGenerator` class
- Cryptographically secure random generation
- Passphrase generation
- Crack time estimation

**Key Methods:**
- `generate()` - Generate strong passwords
- `generate_passphrase()` - Generate memorable passphrases
- `estimate_crack_time()` - Calculate brute-force time

### database.py (6 KB)
SQLite database management. Contains:
- `PasswordDatabase` class
- Password reuse prevention
- Hash storage and verification
- Event logging

**Key Methods:**
- `is_password_reused()` - Check reuse
- `save_password()` - Store hashed password
- `hash_password()` - SHA-256 hashing
- `log_event()` - Log security events

### logger.py (2.2 KB)
Logging system. Contains:
- `AppLogger` class
- File and console logging
- Multiple log levels
- Timestamp tracking

**Log Levels:**
- DEBUG - Detailed diagnostic information
- INFO - General informational messages
- WARNING - Warning messages
- ERROR - Error messages
- CRITICAL - Critical errors

### utils.py (4.8 KB)
Utility functions. Contains:
- Terminal formatting functions
- Color output helpers
- ASCII art banner
- User input helpers

**Key Functions:**
- `print_banner()` - Display ASCII banner
- `print_menu()` - Display menu
- `print_strength_indicator()` - Colored strength display
- `get_input()` - Get styled user input

### requirements.txt (17 bytes)
Python dependencies:
- `colorama==0.4.6` - Terminal colors and formatting

### README.md (19.3 KB)
Complete project documentation with features, installation, usage, and examples.

---

## 🗄️ Database Schema

### passwords.db

#### password_hashes Table
```sql
CREATE TABLE password_hashes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    password_hash TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    username TEXT DEFAULT 'user'
);
```

#### password_logs Table
```sql
CREATE TABLE password_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_type TEXT NOT NULL,
    details TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### View Database Contents
```bash
# Install SQLite command-line (if not installed)
pip install db-sqlite3

# View database
sqlite3 passwords.db

# List tables
.tables

# View password hashes
SELECT * FROM password_hashes;

# View logs
SELECT * FROM password_logs;

# Exit
.quit
```

---

## 📊 Sample Test Cases

### Test 1: Weak Password
```
Input: password
Expected Strength: Weak (Score: 22-37)
Issues Detected: Dictionary word, no uppercase, no special chars
```

### Test 2: Medium Password
```
Input: MyPass123
Expected Strength: Medium (Score: 40-70)
Issues Detected: Needs special characters, slightly short
```

### Test 3: Strong Password
```
Input: Tr0pic@lThund3r!
Expected Strength: Strong (Score: 70+)
Issues Detected: None
Entropy: 100+ bits
```

### Test 4: Generate Password
```
Generated: K0huvV@9L%<)Y4gf
Length: 16 characters
Strength: Strong (Score: 70+)
Entropy: 100+ bits
Crack Time: Billions of years
```

### Test 5: Passphrase
```
Generated: hotel-crystal-forest-charlie
Type: Passphrase (memorable yet secure)
Length: 31 characters
```

---

## 🔍 Log File Location

Log files are created in the `logs/` directory with daily rotation:

```
logs/
├── app_20260509.log
├── app_20260510.log
├── app_20260511.log
└── ...
```

**Log Entry Format:**
```
2026-05-09 13:28:14 - PasswordAnalyzer - INFO - Database initialized successfully
2026-05-09 13:28:24 - PasswordAnalyzer - INFO - Starting password analysis for password of length: 11
2026-05-09 13:28:24 - PasswordAnalyzer - INFO - Password analysis complete. Strength: Weak, Score: 37
```

---

## ⚙️ VS Code Configuration

### Create `.vscode/launch.json`
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Password Analyzer",
            "type": "python",
            "request": "launch",
            "program": "${workspaceFolder}/main.py",
            "console": "integratedTerminal",
            "justMyCode": true
        }
    ]
}
```

### Create `.vscode/settings.json`
```json
{
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "editor.formatOnSave": true,
    "python.formatting.provider": "black",
    "[python]": {
        "editor.defaultFormatter": "ms-python.python"
    }
}
```

### Run in VS Code
- Press `F5` to debug
- Press `Ctrl+F5` to run
- Press `Ctrl+` ` to open terminal

---

## 🐛 Troubleshooting

### Issue: Module not found
```
ModuleNotFoundError: No module named 'colorama'
```
**Solution:**
```bash
pip install colorama==0.4.6
```

### Issue: Python not found
```
'python' is not recognized as an internal or external command
```
**Solution:**
- Install Python 3.8+
- Add Python to PATH
- Use `python3` instead of `python`

### Issue: Permission denied
**Solution:**
```bash
# Windows: Run as Administrator
# macOS/Linux: Use sudo
sudo pip install -r requirements.txt
```

### Issue: Database locked
**Solution:**
- Close all running instances
- Delete `passwords.db`
- Restart application

### Issue: Terminal encoding
**Solution:**
- Change terminal to UTF-8
- Set code page: `chcp 65001`

---

## 🎯 Performance Metrics

| Metric | Value |
|--------|-------|
| Startup Time | <1 second |
| Password Analysis | <100ms |
| Password Generation | <50ms |
| Database Query | <10ms |
| Memory Usage | ~50MB |
| Storage (All Files) | ~600KB |

---

## 📚 Additional Resources

### Python Documentation
- https://docs.python.org/3/
- https://docs.python.org/3/library/sqlite3.html
- https://docs.python.org/3/library/hashlib.html

### Security Standards
- NIST: https://pages.nist.gov/800-63-3/
- OWASP: https://owasp.org/
- CIS: https://www.cisecurity.org/

### Tools & Libraries
- Colorama: https://pypi.org/project/colorama/
- SQLite: https://www.sqlite.org/
- VS Code: https://code.visualstudio.com/

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] All files created successfully
- [ ] Dependencies installed
- [ ] Application starts without errors
- [ ] Menu displays correctly
- [ ] Password analysis works
- [ ] Password generation works
- [ ] Database created
- [ ] Log files created
- [ ] Colors display correctly
- [ ] All features accessible

---

## 🎓 Learning Path

### Beginner
1. Run the application
2. Analyze various passwords
3. Generate passwords
4. Review security tips

### Intermediate
1. Examine the source code
2. Understand entropy calculation
3. Explore database tables
4. Read log files

### Advanced
1. Modify the code
2. Add new features
3. Integrate with other systems
4. Deploy to production

---

## 🚀 Next Steps

1. **Customize** - Modify colors, rules, or features
2. **Extend** - Add new functionality
3. **Deploy** - Create GUI or web version
4. **Share** - Add to portfolio or GitHub
5. **Improve** - Based on user feedback

---

**Happy Analyzing! 🔐**

Version: 1.0.0  
Last Updated: May 2024  
Status: Production Ready ✅
