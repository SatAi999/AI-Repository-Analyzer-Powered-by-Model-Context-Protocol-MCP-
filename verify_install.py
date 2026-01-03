"""
Installation Verification Script
Run this after setup to verify everything is working
"""

import sys
import importlib
from pathlib import Path


def print_section(title):
    """Print section header"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)


def check_python_version():
    """Verify Python version"""
    print("\n✓ Checking Python version...")
    version = sys.version_info
    if version >= (3, 10):
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor} - Need 3.10+")
        return False


def check_required_modules():
    """Verify required modules are installed"""
    print("\n✓ Checking required modules...")
    
    required = [
        ('streamlit', 'Streamlit'),
        ('mcp', 'MCP'),
        ('radon', 'Radon'),
        ('bandit', 'Bandit'),
        ('lizard', 'Lizard'),
        ('git', 'GitPython'),
    ]
    
    all_ok = True
    for module_name, display_name in required:
        try:
            importlib.import_module(module_name)
            print(f"  ✅ {display_name} - installed")
        except ImportError:
            print(f"  ❌ {display_name} - NOT installed")
            all_ok = False
    
    return all_ok


def check_project_structure():
    """Verify project files exist"""
    print("\n✓ Checking project structure...")
    
    required_files = [
        'app.py',
        'mcp_server.py',
        'example_usage.py',
        'requirements.txt',
        'README.md',
        'analyzers/__init__.py',
        'analyzers/architecture_analyzer.py',
        'analyzers/code_smell_detector.py',
        'analyzers/security_analyzer.py',
    ]
    
    all_ok = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - MISSING")
            all_ok = False
    
    return all_ok


def test_analyzers():
    """Test analyzer imports"""
    print("\n✓ Testing analyzer modules...")
    
    try:
        from analyzers import CodeSmellDetector, ArchitectureAnalyzer, SecurityAnalyzer
        print("  ✅ All analyzer classes imported successfully")
        return True
    except Exception as e:
        print(f"  ❌ Error importing analyzers: {e}")
        return False


def test_basic_functionality():
    """Test basic analyzer functionality"""
    print("\n✓ Testing basic functionality...")
    
    try:
        from analyzers import ArchitectureAnalyzer
        
        # Test with current directory
        analyzer = ArchitectureAnalyzer('.')
        result = analyzer._detect_project_type()
        print(f"  ✅ Architecture analyzer works (detected: {result})")
        return True
    except Exception as e:
        print(f"  ❌ Error testing analyzer: {e}")
        return False


def check_env_file():
    """Check if .env file exists"""
    print("\n✓ Checking environment configuration...")
    
    if Path('.env').exists():
        print("  ✅ .env file exists")
        return True
    else:
        print("  ⚠️  .env file not found (optional - create from .env.example)")
        return True  # Not critical


def print_summary(checks):
    """Print final summary"""
    print_section("Verification Summary")
    
    total = len(checks)
    passed = sum(checks)
    
    print(f"\nTests Passed: {passed}/{total}")
    
    if passed == total:
        print("\n✅ All checks passed! You're ready to go.")
        print("\nNext steps:")
        print("  1. Run: streamlit run app.py")
        print("  2. Or: launch.bat (Windows) / ./launch.sh (Linux/Mac)")
        print("  3. Open browser to: http://localhost:8501")
        print("\n📚 See QUICKSTART.md for detailed usage guide")
    else:
        print("\n⚠️  Some checks failed. Please:")
        print("  1. Run: python setup.py")
        print("  2. Or manually install: pip install -r requirements.txt")
        print("  3. Then re-run this verification")


def main():
    """Main verification"""
    print_section("AI Repository Analyzer - Installation Verification")
    
    print("\nThis script verifies that everything is set up correctly.\n")
    
    checks = [
        check_python_version(),
        check_required_modules(),
        check_project_structure(),
        test_analyzers(),
        test_basic_functionality(),
        check_env_file(),
    ]
    
    print_summary(checks)
    
    return all(checks)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
