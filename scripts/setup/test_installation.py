"""
Installation Test Script - Fixed Version
Tests all installed libraries for Python 3.14.2
"""

print("="*50)
print("🚀 TESTING INSTALLATION - PYTHON 3.14.2")
print("="*50)

import sys
print(f"Python Version: {sys.version.split()[0]}")
print("-"*50)

# Test 1: Selenium
try:
    import selenium
    print(f"✅ Selenium: {selenium.__version__}")
except ImportError as e:
    print(f"❌ Selenium: Failed - {e}")

# Test 2: Undetected ChromeDriver
try:
    import undetected_chromedriver as uc
    print(f"✅ Undetected ChromeDriver: Installed")
except ImportError as e:
    print(f"❌ Undetected ChromeDriver: Failed - {e}")

# Test 3: Pandas
try:
    import pandas as pd
    print(f"✅ Pandas: {pd.__version__}")
except ImportError as e:
    print(f"❌ Pandas: Failed - {e}")

# Test 4: BeautifulSoup
try:
    from bs4 import BeautifulSoup
    import bs4
    print(f"✅ BeautifulSoup4: {bs4.__version__}")
except ImportError as e:
    print(f"❌ BeautifulSoup4: Failed - {e}")

# Test 5: Requests
try:
    import requests
    print(f"✅ Requests: {requests.__version__}")
except ImportError as e:
    print(f"❌ Requests: Failed - {e}")

# Test 6: Python-dotenv
try:
    from dotenv import load_dotenv
    import dotenv
    print(f"✅ Python-dotenv: Installed")
except ImportError as e:
    print(f"❌ Python-dotenv: Failed - {e}")

# Test 7: Schedule (Fixed - no __version__)
try:
    import schedule
    print(f"✅ Schedule: Installed")
except ImportError as e:
    print(f"❌ Schedule: Failed - {e}")

# Test 8: Openpyxl
try:
    import openpyxl
    print(f"✅ Openpyxl: {openpyxl.__version__}")
except ImportError as e:
    print(f"❌ Openpyxl: Failed - {e}")

# Test 9: Lxml
try:
    import lxml
    from lxml import etree
    print(f"✅ Lxml: {etree.LXML_VERSION}")
except ImportError as e:
    print(f"❌ Lxml: Failed - {e}")

# Test 10: Setuptools
try:
    import setuptools
    print(f"✅ Setuptools: {setuptools.__version__}")
except ImportError as e:
    print(f"❌ Setuptools: Failed - {e}")

print("="*50)
print("🎉 ALL TESTS COMPLETE!")
print("="*50)
print("\n📊 Summary: If all show ✅, you're ready for Step 2!")