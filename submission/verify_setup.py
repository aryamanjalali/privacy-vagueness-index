"""
Verification script to check project setup
"""

import os
import sys

def check_dependencies():
    """Check if all required packages are installed"""
    print("Checking dependencies...")
    required = [
        'requests', 'bs4', 'pandas', 'sklearn', 
        'matplotlib', 'seaborn', 'textstat', 'numpy'
    ]
    
    missing = []
    for package in required:
        try:
            if package == 'bs4':
                __import__('bs4')
            elif package == 'sklearn':
                __import__('sklearn')
            else:
                __import__(package)
            print(f"  OK: {package}")
        except ImportError:
            print(f"  MISSING: {package}")
            missing.append(package)
    
    return len(missing) == 0, missing

def check_directories():
    """Check if required directories exist"""
    print("\nChecking directory structure...")
    dirs = [
        'data/policies',
        'data/fallback',
        'results'
    ]
    
    all_exist = True
    for dir_path in dirs:
        if os.path.exists(dir_path):
            print(f"  OK: {dir_path}/")
        else:
            print(f"  MISSING: {dir_path}/")
            os.makedirs(dir_path, exist_ok=True)
            print(f"    Created: {dir_path}/")
            all_exist = False
    
    return all_exist

def check_files():
    """Check if required files exist"""
    print("\nChecking required files...")
    files = [
        'scraper.py',
        'analysis.py',
        'requirements.txt',
        'project_report.md',
        'README.md'
    ]
    
    all_exist = True
    for file in files:
        if os.path.exists(file):
            print(f"  OK: {file}")
        else:
            print(f"  MISSING: {file}")
            all_exist = False
    
    return all_exist

def main():
    """Run all verification checks"""
    print("=" * 60)
    print("Privacy Vagueness Index - Setup Verification")
    print("=" * 60)
    
    # Check dependencies
    deps_ok, missing = check_dependencies()
    
    # Check directories
    dirs_ok = check_directories()
    
    # Check files
    files_ok = check_files()
    
    # Summary
    print("\n" + "=" * 60)
    print("Verification Summary")
    print("=" * 60)
    
    if deps_ok and dirs_ok and files_ok:
        print("\nAll checks passed! Project is ready to run.")
        print("\nNext steps:")
        print("  1. Run: python scraper.py")
        print("  2. Run: python analysis.py")
        print("  Or run: python run_all.py (for complete pipeline)")
        return 0
    else:
        print("\nSome checks failed. Please fix the following:")
        if not deps_ok:
            print(f"\n  Missing dependencies: {', '.join(missing)}")
            print("  Install with: pip install -r requirements.txt")
        if not dirs_ok:
            print("\n  Some directories were missing (now created)")
        if not files_ok:
            print("\n  Some required files are missing")
        return 1

if __name__ == "__main__":
    sys.exit(main())

