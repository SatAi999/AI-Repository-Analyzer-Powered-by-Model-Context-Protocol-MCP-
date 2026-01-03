# 🧪 Testing Guide

## Testing the AI Repository Analyzer

This guide helps you test the analyzer with different types of projects.

---

## Quick Test with Sample Project

### Option 1: Test with This Project Itself

The analyzer can analyze itself! This is meta and demonstrates self-awareness:

```bash
# In Streamlit UI
Repository Path: D:\AI GitHub Repo Analyzer via MCP

# Or via Python
python example_usage.py "D:\AI GitHub Repo Analyzer via MCP"
```

**Expected Results:**
- ✅ Project Type: Python Project
- ✅ Architectural Style: Modular structure
- ✅ Some code smells (we intentionally left a few for demo)
- ✅ Security: Should be clean

---

## Option 2: Create a Test Repository

### Minimal Test Repo (Good Code)

Create a folder with this structure:

```
test-good-repo/
├── src/
│   ├── models/
│   │   └── user.py
│   ├── services/
│   │   └── user_service.py
│   └── main.py
└── tests/
    └── test_user.py
```

**src/models/user.py:**
```python
class User:
    """User model"""
    def __init__(self, name: str, email: str):
        self.name = name
        self.email = email
    
    def validate(self) -> bool:
        """Validate user data"""
        return bool(self.name and self.email)
```

**Expected Results:**
- ✅ Clean architecture
- ✅ No code smells
- ✅ No security issues

---

### Test Repo with Issues (Bad Code)

Create a folder with intentional issues:

```
test-bad-repo/
└── bad_code.py
```

**bad_code.py:**
```python
import os

# Hardcoded secret (security issue)
API_KEY = "sk-1234567890abcdef"
PASSWORD = "admin123"

# God class (code smell)
class Everything:
    def __init__(self):
        self.data = []
        self.cache = {}
        self.config = {}
        self.users = []
        self.sessions = []
        
    def method1(self): pass
    def method2(self): pass
    def method3(self): pass
    def method4(self): pass
    def method5(self): pass
    def method6(self): pass
    def method7(self): pass
    def method8(self): pass
    def method9(self): pass
    def method10(self): pass
    def method11(self): pass
    def method12(self): pass
    def method13(self): pass
    def method14(self): pass
    def method15(self): pass
    def method16(self): pass
    def method17(self): pass
    def method18(self): pass
    def method19(self): pass
    def method20(self): pass

# Long function (code smell)
def process_everything(data, config, options, settings, params):
    """This function is too long"""
    result = []
    
    # Line 1
    # Line 2
    # ... (add 50+ lines of code)
    for i in range(100):
        if i > 0:
            if i > 10:
                if i > 20:
                    if i > 30:
                        if i > 40:  # Deep nesting
                            result.append(i)
    
    return result

# SQL Injection risk (security issue)
def get_user(username):
    query = f"SELECT * FROM users WHERE name = '{username}'"
    return execute(query)

# Unsafe eval (security issue)
def calculate(expression):
    return eval(expression)

# Missing error handling (code smell)
def read_file(path):
    f = open(path)  # No encoding, no error handling
    return f.read()

# Magic numbers (code smell)
def calculate_discount(price):
    if price > 100:
        return price * 0.85
    elif price > 50:
        return price * 0.92
    return price
```

**Expected Results:**
- 🔴 Critical: Hardcoded secrets
- 🔴 Critical: SQL injection
- 🟠 High: Unsafe eval
- 🟠 High: God class
- 🟠 High: Long function
- 🟡 Medium: Deep nesting
- 🟡 Medium: Missing error handling
- 🔵 Low: Magic numbers

---

## Option 3: Test with Real Projects

### Django Project
```bash
git clone https://github.com/django/django
python example_usage.py /path/to/django
```

**Expected:**
- Project Type: Python Project (Django framework)
- Architectural Style: Monolithic MVC
- Many design patterns

### Flask Project
```bash
git clone https://github.com/pallets/flask
python example_usage.py /path/to/flask
```

### FastAPI Project
```bash
git clone https://github.com/tiangolo/fastapi
python example_usage.py /path/to/fastapi
```

---

## Testing Scenarios

### Scenario 1: Architecture Understanding
**Goal:** Test if analyzer understands project structure

**Steps:**
1. Analyze any Python project
2. Go to Architecture tab
3. Check if:
   - ✅ Project type detected correctly
   - ✅ Directory purposes make sense
   - ✅ Entry points identified

**Success Criteria:**
- Correctly identifies framework
- Directory purposes are accurate
- Finds main.py or similar entry points

---

### Scenario 2: Code Smell Detection
**Goal:** Test smell detection accuracy

**Steps:**
1. Create test-bad-repo (above)
2. Analyze it
3. Go to Code Smells tab

**Success Criteria:**
- ✅ Detects God class
- ✅ Detects long function
- ✅ Detects deep nesting
- ✅ Detects magic numbers
- ✅ Severity levels correct

---

### Scenario 3: Security Scanning
**Goal:** Test security detection

**Steps:**
1. Use bad_code.py example
2. Analyze it
3. Go to Security tab

**Success Criteria:**
- ✅ Finds hardcoded secrets
- ✅ Finds SQL injection
- ✅ Finds unsafe eval
- ✅ Shows CWE IDs
- ✅ Provides remediation

---

### Scenario 4: Full Analysis
**Goal:** Test comprehensive reporting

**Steps:**
1. Analyze any project
2. Go to Full Report tab
3. Click "Generate Full Report"

**Success Criteria:**
- ✅ Shows executive summary
- ✅ Calculates health score
- ✅ Provides recommendations
- ✅ Production readiness assessment

---

## Performance Testing

### Small Repo (< 100 files)
**Expected:** < 5 seconds

### Medium Repo (100-500 files)
**Expected:** 5-15 seconds

### Large Repo (500+ files)
**Expected:** 15-30 seconds

---

## UI Testing

### Responsive Design
1. Resize browser window
2. Check layout adapts
3. Test on mobile (if applicable)

### Dark Theme
1. Verify all text is readable
2. Check contrast ratios
3. Test syntax highlighting

### Interactions
1. Test all buttons
2. Expand/collapse cards
3. Switch between tabs
4. Test sidebar actions

---

## Edge Cases

### Empty Repository
```python
# Create empty folder
mkdir empty-repo
# Analyze it
```
**Expected:** Graceful handling, clear message

### Very Large File
**Expected:** Skips files > 5MB, no crash

### Non-Python Repository
```bash
# Test with a JavaScript project
```
**Expected:** Limited results, doesn't crash

### Corrupted Files
**Expected:** Skips problematic files, continues

---

## Automated Testing (Future)

### Unit Tests
```python
# tests/test_analyzers.py
def test_god_class_detection():
    detector = CodeSmellDetector('test-bad-repo')
    smells = detector.analyze()
    assert any(s.smell_type == 'God Class' for s in smells)

def test_security_detection():
    analyzer = SecurityAnalyzer('test-bad-repo')
    issues = analyzer.analyze()
    assert any(i.issue_type == 'Hardcoded Password' for i in issues)
```

### Integration Tests
```python
def test_full_workflow():
    # Set repo
    # Run analysis
    # Verify results
    pass
```

---

## Troubleshooting Tests

### Issue: "No Python files found"
**Solution:** Check repository contains .py files

### Issue: "Analysis takes forever"
**Solution:** Check for huge files or deep directory nesting

### Issue: "No smells detected in bad code"
**Solution:** Verify analyzer is looking at correct files

### Issue: "False positives"
**Solution:** Adjust thresholds in analyzer code

---

## Test Results Template

```markdown
## Test Report

**Date:** 2026-01-04
**Repo:** test-bad-repo
**Version:** 1.0.0

### Architecture Analysis
- ✅ Project Type: Python Project
- ✅ Metrics: 1 file, 50 lines
- ⚠️  No entry points (expected for test)

### Code Smells
- ✅ God Class: 1 detected
- ✅ Long Function: 1 detected
- ✅ Deep Nesting: 1 detected
- ✅ Magic Numbers: 1 detected

### Security
- ✅ Hardcoded Secret: 2 detected
- ✅ SQL Injection: 1 detected
- ✅ Unsafe Eval: 1 detected

### Performance
- Analysis Time: 2.3s
- Memory Usage: ~50MB

### Issues
- None

### Conclusion
✅ All tests passed
```

---

## Continuous Testing

### Pre-commit
```bash
# Test before commits
python -m pytest tests/
```

### CI/CD
```yaml
# .github/workflows/test.yml
name: Test
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - run: pip install -r requirements.txt
      - run: python -m pytest tests/
```

---

## User Acceptance Testing

### Checklist for New Users

- [ ] Can connect to repository
- [ ] Architecture tab loads
- [ ] Code smells tab works
- [ ] Security tab functions
- [ ] Full report generates
- [ ] UI is responsive
- [ ] Dark theme looks good
- [ ] Results make sense
- [ ] Suggestions are helpful
- [ ] No crashes or errors

---

<div align="center">

**Happy Testing! 🧪**

Found a bug? Please report it on GitHub Issues.

</div>
