"""
Setup script for AI Repository Analyzer
Helps users get started quickly
"""

import subprocess
import sys
import os
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80 + "\n")


def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    if sys.version_info < (3, 10):
        print("❌ Error: Python 3.10 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True


def create_virtual_environment():
    """Create virtual environment"""
    print("\nCreating virtual environment...")
    
    venv_path = Path("venv")
    if venv_path.exists():
        print("✓ Virtual environment already exists")
        return True
    
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✓ Virtual environment created")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False


def get_pip_command():
    """Get the pip command based on OS"""
    if sys.platform == "win32":
        return str(Path("venv") / "Scripts" / "pip.exe")
    else:
        return str(Path("venv") / "bin" / "pip")


def install_dependencies():
    """Install required dependencies"""
    print("\nInstalling dependencies...")
    
    pip_cmd = get_pip_command()
    
    try:
        # Upgrade pip
        print("  Upgrading pip...")
        subprocess.run([pip_cmd, "install", "--upgrade", "pip"], 
                      check=True, capture_output=True)
        
        # Install requirements
        print("  Installing packages (this may take a few minutes)...")
        result = subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], 
                               check=True, capture_output=True, text=True)
        
        print("✓ All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies")
        print(f"   Error: {e.stderr}")
        return False


def setup_env_file():
    """Setup environment file"""
    print("\nSetting up environment file...")
    
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if env_file.exists():
        print("✓ .env file already exists")
        return True
    
    if env_example.exists():
        try:
            import shutil
            shutil.copy(env_example, env_file)
            print("✓ Created .env file from template")
            print("  Note: Edit .env to add your API keys if needed")
            return True
        except Exception as e:
            print(f"⚠️  Could not create .env file: {e}")
            print("  You can manually copy .env.example to .env")
            return True
    
    return True


def print_next_steps():
    """Print next steps for user"""
    print_header("🎉 Setup Complete!")
    
    print("Next steps:\n")
    
    if sys.platform == "win32":
        print("1. Activate virtual environment:")
        print("   venv\\Scripts\\activate\n")
    else:
        print("1. Activate virtual environment:")
        print("   source venv/bin/activate\n")
    
    print("2. Launch the Streamlit UI:")
    print("   streamlit run app.py\n")
    
    print("   OR use the Python API:")
    print("   python example_usage.py /path/to/your/repo\n")
    
    print("3. Open your browser to: http://localhost:8501\n")
    
    print("4. Enter your repository path and start analyzing!\n")
    
    print("📚 Documentation:")
    print("   • README.md - Full documentation")
    print("   • QUICKSTART.md - Quick start guide")
    print("   • example_usage.py - Python API examples\n")
    
    print("💡 Tips:")
    print("   • Test with any Python repository")
    print("   • Start with Architecture tab to understand structure")
    print("   • Check QUICKSTART.md for detailed usage guide\n")


def main():
    """Main setup function"""
    print_header("🔍 AI Repository Analyzer - Setup")
    
    print("This script will help you set up the project.\n")
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        print("\n❌ Setup failed")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed")
        sys.exit(1)
    
    # Setup environment file
    setup_env_file()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()
