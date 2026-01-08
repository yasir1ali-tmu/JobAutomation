"""
Component Testing Script
Tests all installed components and modules
"""

import sys
from pathlib import Path
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

def print_section(title):
    """Print section header"""
    print(f"\n{'='*60}")
    print(f"{Fore.CYAN}{title.center(60)}{Style.RESET_ALL}")
    print('='*60)

def test_imports():
    """Test all required imports"""
    print_section("Testing Package Imports")
    
    packages = {
        'selenium': 'selenium',
        'webdriver_manager': 'webdriver-manager',
        'undetected_chromedriver': 'undetected-chromedriver',
        'pandas': 'pandas',
        'openpyxl': 'openpyxl',
        'requests': 'requests',
        'bs4': 'beautifulsoup4',
        'fake_useragent': 'fake-useragent',
        'PIL': 'pillow',
        'schedule': 'schedule',
        'colorama': 'colorama',
        'yaml': 'pyyaml',
        'httpx': 'httpx'
    }
    
    results = []
    for module, package in packages.items():
        try:
            __import__(module)
            print(f"{Fore.GREEN}✓{Style.RESET_ALL} {package.ljust(30)} - Installed")
            results.append(True)
        except ImportError:
            print(f"{Fore.RED}✗{Style.RESET_ALL} {package.ljust(30)} - Missing")
            results.append(False)
    
    return all(results)

def test_config():
    """Test configuration files"""
    print_section("Testing Configuration")
    
    config_dir = Path("config")
    results = []
    
    # Check config directory
    if config_dir.exists():
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} Config directory exists")
        results.append(True)
    else:
        print(f"{Fore.RED}✗{Style.RESET_ALL} Config directory missing")
        results.append(False)
    
    # Check settings.yaml
    settings_file = config_dir / "settings.yaml"
    if settings_file.exists():
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} settings.yaml exists")
        results.append(True)
        
        # Try loading config
        try:
            import yaml
            with open(settings_file, 'r') as f:
                config = yaml.safe_load(f)
            print(f"{Fore.GREEN}✓{Style.RESET_ALL} settings.yaml is valid YAML")
            print(f"  {Fore.CYAN}→{Style.RESET_ALL} Platforms: {config.get('job_search', {}).get('platforms', [])}")
            results.append(True)
        except Exception as e:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Error loading settings.yaml: {e}")
            results.append(False)
    else:
        print(f"{Fore.RED}✗{Style.RESET_ALL} settings.yaml missing")
        results.append(False)
    
    # Check config_loader.py
    config_loader = config_dir / "config_loader.py"
    if config_loader.exists():
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} config_loader.py exists")
        results.append(True)
        
        # Try importing
        try:
            sys.path.insert(0, str(config_dir.parent))
            from config.config_loader import config
            print(f"{Fore.GREEN}✓{Style.RESET_ALL} config_loader.py imports successfully")
            results.append(True)
        except Exception as e:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Error importing config_loader: {e}")
            results.append(False)
    else:
        print(f"{Fore.RED}✗{Style.RESET_ALL} config_loader.py missing")
        results.append(False)
    
    return all(results)

def test_scripts():
    """Test script files"""
    print_section("Testing Scripts")
    
    scripts_dir = Path("scripts")
    results = []
    
    required_dirs = {
        'bypass': ['stealth_browser.py', 'rate_limiter.py'],
        'ai': ['resume_optimizer.py'],
        'utils': ['job_data_manager.py']
    }
    
    for dir_name, files in required_dirs.items():
        dir_path = scripts_dir / dir_name
        
        if dir_path.exists():
            print(f"\n{Fore.CYAN}[{dir_name}]{Style.RESET_ALL}")
            results.append(True)
            
            for file_name in files:
                file_path = dir_path / file_name
                if file_path.exists():
                    print(f"  {Fore.GREEN}✓{Style.RESET_ALL} {file_name}")
                    results.append(True)
                else:
                    print(f"  {Fore.RED}✗{Style.RESET_ALL} {file_name} missing")
                    results.append(False)
        else:
            print(f"\n{Fore.RED}✗{Style.RESET_ALL} {dir_name} directory missing")
            results.append(False)
    
    return all(results)

def test_data_structure():
    """Test data directory structure"""
    print_section("Testing Data Structure")
    
    required_dirs = [
        'data',
        'data/excel',
        'data/screenshots',
        'data/logs',
        'output',
        'output/daily',
        'output/archive',
        'chrome_automation_profile'
    ]
    
    results = []
    for dir_path in required_dirs:
        path = Path(dir_path)
        if path.exists():
            print(f"{Fore.GREEN}✓{Style.RESET_ALL} {dir_path}")
            results.append(True)
        else:
            print(f"{Fore.YELLOW}!{Style.RESET_ALL} {dir_path} - Creating...")
            try:
                path.mkdir(parents=True, exist_ok=True)
                print(f"  {Fore.GREEN}✓{Style.RESET_ALL} Created successfully")
                results.append(True)
            except Exception as e:
                print(f"  {Fore.RED}✗{Style.RESET_ALL} Failed to create: {e}")
                results.append(False)
    
    return all(results)

def test_ai_components():
    """Test AI components"""
    print_section("Testing AI Components")
    
    results = []
    
    try:
        sys.path.insert(0, str(Path.cwd()))
        from scripts.ai.resume_optimizer import ResumeOptimizer
        
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} ResumeOptimizer imported successfully")
        results.append(True)
        
        # Test basic functionality
        optimizer = ResumeOptimizer()
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} ResumeOptimizer initialized")
        results.append(True)
        
        # Test job description analysis
        test_job = "Python developer needed with Django and AWS experience"
        analysis = optimizer.analyze_job_description(test_job)
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} Job analysis working")
        print(f"  {Fore.CYAN}→{Style.RESET_ALL} Found skills: {len(analysis['required_skills'])}")
        results.append(True)
        
    except Exception as e:
        print(f"{Fore.RED}✗{Style.RESET_ALL} AI components error: {e}")
        results.append(False)
    
    return all(results)

def test_data_manager():
    """Test data manager"""
    print_section("Testing Data Manager")
    
    results = []
    
    try:
        from scripts.utils.job_data_manager import JobDataManager
        
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} JobDataManager imported")
        results.append(True)
        
        manager = JobDataManager()
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} JobDataManager initialized")
        results.append(True)
        
        # Test adding a job
        test_job = {
            'title': 'Test Job',
            'company': 'Test Company',
            'location': 'Remote',
            'platform': 'Test',
            'match_score': 80
        }
        
        job_id = manager.add_job(test_job)
        if job_id:
            print(f"{Fore.GREEN}✓{Style.RESET_ALL} Job added successfully (ID: {job_id})")
            results.append(True)
        else:
            print(f"{Fore.RED}✗{Style.RESET_ALL} Failed to add job")
            results.append(False)
        
        # Test statistics
        stats = manager.get_statistics()
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} Statistics generated")
        print(f"  {Fore.CYAN}→{Style.RESET_ALL} Total jobs: {stats['total_jobs']}")
        results.append(True)
        
    except Exception as e:
        print(f"{Fore.RED}✗{Style.RESET_ALL} Data manager error: {e}")
        results.append(False)
    
    return all(results)

def test_stealth_browser():
    """Test stealth browser (without launching)"""
    print_section("Testing Stealth Browser")
    
    results = []
    
    try:
        from scripts.bypass.stealth_browser import StealthBrowser
        
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} StealthBrowser imported")
        results.append(True)
        
        browser = StealthBrowser(headless=True)
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} StealthBrowser initialized")
        results.append(True)
        
        print(f"{Fore.YELLOW}⚠{Style.RESET_ALL}  Browser launch test skipped (run manually)")
        
    except Exception as e:
        print(f"{Fore.RED}✗{Style.RESET_ALL} Stealth browser error: {e}")
        results.append(False)
    
    return all(results)

def test_rate_limiter():
    """Test rate limiter"""
    print_section("Testing Rate Limiter")
    
    results = []
    
    try:
        from scripts.bypass.rate_limiter import RateLimiter
        
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} RateLimiter imported")
        results.append(True)
        
        limiter = RateLimiter(max_per_hour=15, max_per_day=100)
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} RateLimiter initialized")
        results.append(True)
        
        # Test check
        can_proceed = limiter.can_proceed()
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} Rate check working: {can_proceed}")
        results.append(True)
        
        # Get stats
        stats = limiter.get_stats()
        print(f"{Fore.GREEN}✓{Style.RESET_ALL} Statistics retrieved")
        print(f"  {Fore.CYAN}→{Style.RESET_ALL} Hourly remaining: {stats['hourly_remaining']}")
        print(f"  {Fore.CYAN}→{Style.RESET_ALL} Daily remaining: {stats['daily_remaining']}")
        results.append(True)
        
    except Exception as e:
        print(f"{Fore.RED}✗{Style.RESET_ALL} Rate limiter error: {e}")
        results.append(False)
    
    return all(results)

def main():
    """Run all tests"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{'JOB AUTOMATION - COMPONENT TESTING'.center(60)}")
    print(f"{'='*60}{Style.RESET_ALL}\n")
    
    all_tests = {
        'Package Imports': test_imports,
        'Configuration': test_config,
        'Scripts': test_scripts,
        'Data Structure': test_data_structure,
        'AI Components': test_ai_components,
        'Data Manager': test_data_manager,
        'Stealth Browser': test_stealth_browser,
        'Rate Limiter': test_rate_limiter
    }
    
    results = {}
    
    for test_name, test_func in all_tests.items():
        try:
            result = test_func()
            results[test_name] = result
        except Exception as e:
            print(f"\n{Fore.RED}✗ Test failed: {test_name}{Style.RESET_ALL}")
            print(f"  Error: {e}")
            results[test_name] = False
    
    # Summary
    print_section("TEST SUMMARY")
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = f"{Fore.GREEN}PASS{Style.RESET_ALL}" if result else f"{Fore.RED}FAIL{Style.RESET_ALL}"
        print(f"{status} - {test_name}")
    
    print(f"\n{Fore.CYAN}Total: {passed}/{total} tests passed{Style.RESET_ALL}")
    
    if passed == total:
        print(f"\n{Fore.GREEN}{'✓ ALL TESTS PASSED! ✓'.center(60)}{Style.RESET_ALL}")
        print(f"\n{Fore.CYAN}🚀 System is ready to use!{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.YELLOW}{'⚠ SOME TESTS FAILED'.center(60)}{Style.RESET_ALL}")
        print(f"\n{Fore.YELLOW}Please fix the failed components before proceeding.{Style.RESET_ALL}")
    
    print("\n" + "="*60 + "\n")

if __name__ == "__main__":
    main()