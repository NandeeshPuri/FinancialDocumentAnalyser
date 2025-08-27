#!/usr/bin/env python3
"""
Setup script for Financial Document Analyzer
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 10):
        print("❌ Python 3.10 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def create_virtual_environment():
    """Create virtual environment if it doesn't exist"""
    venv_path = Path("env")
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    print("Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "env"], check=True)
        print("✅ Virtual environment created")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def install_dependencies():
    """Install required dependencies"""
    print("Installing dependencies...")
    try:
        # Determine the pip executable
        if os.name == 'nt':  # Windows
            pip_cmd = "env\\Scripts\\pip"
        else:  # Unix/Linux/macOS
            pip_cmd = "env/bin/pip"
        
        subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file from template"""
    env_file = Path(".env")
    env_example = Path("env_example.txt")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if env_example.exists():
        print("Creating .env file from template...")
        try:
            shutil.copy(env_example, env_file)
            print("✅ .env file created")
            print("⚠️  Please edit .env file and add your OpenAI API key")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False
    else:
        print("Creating .env file...")
        try:
            with open(env_file, "w") as f:
                f.write("# Environment variables for Financial Document Analyzer\n")
                f.write("# Add your OpenAI API key below\n")
                f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
                f.write("\n# Optional settings\n")
                f.write("# DEBUG=false\n")
                f.write("# LOG_LEVEL=INFO\n")
            print("✅ .env file created")
            print("⚠️  Please edit .env file and add your OpenAI API key")
            return True
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
            return False

def create_data_directory():
    """Create data directory if it doesn't exist"""
    data_dir = Path("data")
    if data_dir.exists():
        print("✅ Data directory already exists")
        return True
    
    try:
        data_dir.mkdir(exist_ok=True)
        print("✅ Data directory created")
        return True
    except Exception as e:
        print(f"❌ Failed to create data directory: {e}")
        return False

def test_installation():
    """Test if the installation was successful"""
    print("Testing installation...")
    try:
        # Test importing key modules
        import fastapi
        import crewai
        import langchain_openai
        import sqlalchemy
        print("✅ All key modules imported successfully")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def main():
    """Main setup function"""
    print("🚀 Financial Document Analyzer Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Create data directory
    if not create_data_directory():
        sys.exit(1)
    
    # Test installation
    if not test_installation():
        print("⚠️  Installation completed with warnings")
    else:
        print("✅ Installation completed successfully")
    
    print("\n📝 Next steps:")
    print("1. Edit .env file and add your OpenAI API key")
    print("2. Activate the virtual environment:")
    if os.name == 'nt':  # Windows
        print("   .\\env\\Scripts\\Activate.ps1")
    else:  # Unix/Linux/macOS
        print("   source env/bin/activate")
    print("3. Start the application:")
    print("   python main.py")
    print("4. Test the application:")
    print("   python test_app.py")
    print("\n🌐 API Documentation will be available at: http://localhost:8000/docs")

if __name__ == "__main__":
    main()
