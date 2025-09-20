#!/usr/bin/env python3
"""
Test script to verify all imports work correctly.
This should run without any import errors after fixing requirements.txt
"""

import sys
import importlib

def test_import(module_name, package_name=None):
    """Test if a module can be imported successfully."""
    try:
        if package_name:
            module = importlib.import_module(module_name, package=package_name)
        else:
            module = importlib.import_module(module_name)
        print(f"✓ {module_name} imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Failed to import {module_name}: {e}")
        return False
    except Exception as e:
        print(f"✗ Error importing {module_name}: {e}")
        return False

def main():
    """Test all required imports."""
    print("Testing package imports...")
    print("=" * 50)
    
    # List of modules to test
    modules_to_test = [
        "numpy",
        "pandas", 
        "matplotlib",
        "matplotlib.pyplot",
        "requests",
        "flask",
        "sklearn",
        "sklearn.linear_model",
        "seaborn",
        "plotly",
        "plotly.express"
    ]
    
    success_count = 0
    total_count = len(modules_to_test)
    
    for module in modules_to_test:
        if test_import(module):
            success_count += 1
    
    print("=" * 50)
    print(f"Import test results: {success_count}/{total_count} successful")
    
    if success_count == total_count:
        print("🎉 All imports successful! Dependencies are working correctly.")
        return True
    else:
        print("❌ Some imports failed. Check your requirements.txt file.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
