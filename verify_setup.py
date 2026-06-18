#!/usr/bin/env python
"""
Verification script for interview environment setup
"""
import sys

def check_python_version():
    """Check Python version >= 3.10"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"[OK] Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"[FAIL] Python {version.major}.{version.minor} - Need Python 3.10+")
        return False

def check_imports():
    """Check required packages"""
    packages = [
        ('django', 'Django'),
        ('rest_framework', 'Django REST Framework'),
        ('django_extensions', 'Django Extensions'),
        ('debug_toolbar', 'Django Debug Toolbar'),
        ('psycopg2', 'psycopg2'),
        ('PIL', 'Pillow'),
        ('decouple', 'python-decouple'),
        ('requests', 'requests'),
        ('pytest', 'pytest'),
        ('factory', 'factory-boy'),
        ('faker', 'Faker'),
    ]

    all_ok = True
    for import_name, display_name in packages:
        try:
            __import__(import_name)
            print(f"[OK] {display_name}")
        except ImportError:
            print(f"[FAIL] {display_name} - Not installed")
            all_ok = False

    return all_ok

def main():
    print("=" * 50)
    print("Shuriii Interview Setup Verification")
    print("=" * 50)
    print()

    checks = [
        ("Python Version", check_python_version),
        ("Package Imports", check_imports),
    ]

    results = []
    for name, check_func in checks:
        print(f"\n{name}:")
        print("-" * 50)
        results.append(check_func())

    print("\n" + "=" * 50)
    if all(results):
        print("[OK] All checks passed! You're ready for the interview.")
        print("=" * 50)
        return 0
    else:
        print("[FAIL] Some checks failed. Please fix the issues above.")
        print("=" * 50)
        return 1

if __name__ == "__main__":
    sys.exit(main())
