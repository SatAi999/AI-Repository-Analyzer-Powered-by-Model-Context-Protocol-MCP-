# 🚀 Quick Start Guide

## Installation & Setup

### 1. Install Dependencies

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### 2. Launch the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## First Time Usage

### Step 1: Connect Repository

1. Look at the **left sidebar**
2. Find the **"Repository Path"** text input
3. Enter the **full absolute path** to your repository
   - Example (Windows): `C:\Users\YourName\Projects\my-repo`
   - Example (Mac/Linux): `/home/username/projects/my-repo`
4. Click **"🔗 Connect Repository"**
5. You should see **"✓ Repository connected!"**

### Step 2: Run Analysis

Choose from quick actions in the sidebar:

- **🏗️ Analyze Architecture** - Understand project structure
- **🔍 Find Code Smells** - Detect quality issues
- **🔒 Security Scan** - Find vulnerabilities
- **📊 Full Analysis** - Complete report

---

## Understanding the Tabs

### 🏗️ Architecture Tab
**What it shows:**
- Project type (Django, Flask, etc.)
- Architectural style (MVC, Clean Architecture)
- Design patterns used
- Directory structure tree
- Entry points
- Code metrics

**When to use:**
- Understanding a new codebase
- Documenting architecture
- Evaluating design decisions

---

### 🔍 Code Smells Tab
**What it shows:**
- God Classes (too many responsibilities)
- Long Functions (hard to maintain)
- Deep Nesting (complex logic)
- Duplicate Code
- Poor Naming
- Missing Error Handling

**Severity Levels:**
- 🔴 **Critical** - Fix immediately
- 🟠 **High** - Fix soon
- 🟡 **Medium** - Should fix
- 🔵 **Low** - Nice to fix

**When to use:**
- Code review preparation
- Refactoring planning
- Quality improvement

---

### 🔒 Security Tab
**What it shows:**
- Hardcoded secrets (passwords, API keys)
- SQL injection risks
- Command injection risks
- Unsafe eval usage
- Weak cryptography
- Path traversal vulnerabilities

**When to use:**
- Pre-deployment security check
- Security audit
- Compliance requirements

---

### 💬 AI Assistant Tab
**What it does:**
- Answer questions about your codebase
- Explain architecture
- Suggest improvements
- Assess production readiness

**Quick Questions Available:**
- 🏗️ Explain the architecture
- 🔍 Find biggest issues
- ✨ Suggest improvements
- 📦 Production readiness

---

### 📊 Full Report Tab
**What it shows:**
- Executive summary
- Health score (0-100)
- Production readiness assessment
- Senior engineer recommendations
- Complete analysis of all categories

**When to use:**
- Stakeholder presentations
- Team reviews
- Documentation

---

## Reading the Results

### Understanding Health Scores

```
90-100: Excellent ✅
70-89:  Good ⭐
50-69:  Needs Work ⚠️
0-49:   Critical Issues ❌
```

### Production Readiness Levels

**✅ PRODUCTION READY**
- 0 critical issues
- Less than 10 total issues
- Good architecture
- No security risks

**⚠️ NEEDS IMPROVEMENT**
- No critical issues
- 10-30 total issues
- Some refactoring needed

**❌ NOT READY**
- Has critical issues
- Security vulnerabilities
- Major architecture problems

---

## Common Issues & Solutions

### "Invalid repository path"
**Solution:** Make sure you entered the **full absolute path**, not a relative path.
```
❌ Wrong: ./my-repo
✅ Correct: C:\Users\YourName\Projects\my-repo
```

### No code smells detected but you know there are issues
**Solution:** The analyzer focuses on Python files. Ensure:
- Your repo contains `.py` files
- Files are not in ignored directories (venv, node_modules)

### Analysis takes too long
**Solution:** 
- Analyzer skips large files (> 5MB by default)
- Ignores common directories (venv, node_modules)
- For huge repos, consider analyzing specific subdirectories

---

## Advanced Usage

### Analyzing Specific Directories

Instead of the entire repo, you can:
1. Connect to a subdirectory
2. Example: `C:\Users\YourName\Projects\my-repo\src`

### Exporting Results

Currently, results are displayed in the UI. To save:
1. Use browser "Print to PDF" feature
2. Or copy results from each tab

---

## Tips for Best Results

1. **Clean Your Repo First**
   - Remove or gitignore: `venv/`, `node_modules/`, `.git/`
   - These are automatically skipped

2. **Start with Architecture**
   - Understanding structure helps interpret other results

3. **Fix Critical Issues First**
   - Focus on red badges before yellow/blue

4. **Use AI Assistant**
   - Ask "Why is this a problem?"
   - Get context-specific advice

5. **Iterate**
   - Fix issues, re-run analysis
   - Track improvement over time

---

## Example Workflow

### For a New Codebase

```
1. Connect repository
2. Run Architecture Analysis
   → Understand project structure
3. Read AI Assistant summary
   → Get high-level overview
4. Run Full Analysis
   → Identify all issues
5. Fix critical issues
6. Re-run analysis
   → Verify improvements
```

### For Code Review

```
1. Connect repository
2. Run Code Smells + Security
   → Focus on quality & safety
3. Export findings
   → Share with team
4. Create tickets for issues
   → Track in your project management tool
```

### For Refactoring

```
1. Run Code Smells analysis
   → Identify technical debt
2. Ask AI: "Suggest improvements"
   → Get refactoring ideas
3. Prioritize by severity
   → Critical first, then high
4. Refactor incrementally
5. Re-analyze after changes
   → Measure improvement
```

---

## Keyboard Shortcuts

(Streamlit default shortcuts)

- `R` - Rerun the app
- `C` - Clear cache
- `/` - Focus search

---

## Getting Help

### In the App
- Hover over info icons (ℹ️) for tooltips
- Expand issue cards for detailed explanations

### Documentation
- Read README.md for full details
- Check code comments in analyzers/

### Community
- Open GitHub issue for bugs
- Suggest features via GitHub discussions

---

## Next Steps

Once comfortable with basics:

1. **Customize Analysis**
   - Edit analyzer files
   - Add custom rules

2. **Integrate with CI/CD**
   - Run analysis in GitHub Actions
   - Fail builds on critical issues

3. **Team Usage**
   - Share insights in code reviews
   - Use as teaching tool

---

<div align="center">

**Happy Analyzing! 🔍**

Need more help? Check the [README.md](README.md) for detailed documentation.

</div>
