"""
Stealth Browser - Fixed Version (No Profile Issues)
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import random
import time
from pathlib import Path
import tempfile
import os

class StealthBrowser:
    """Simple stealth browser - no profile conflicts"""
    
    def __init__(self, headless=False, use_profile=True):
        self.headless = headless
        self.use_profile = use_profile
        self.driver = None
        
        # User agents
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36',
        ]
        
    def create_driver(self):
        """Create Chrome driver"""
        
        try:
            print("🔧 Creating browser...")
            
            # Chrome options
            options = Options()
            
            # User agent
            user_agent = random.choice(self.user_agents)
            options.add_argument(f'user-agent={user_agent}')
            
            # Basic settings
            options.add_argument('--disable-blink-features=AutomationControlled')
            options.add_argument('--start-maximized')
            options.add_argument('--disable-notifications')
            options.add_argument('--disable-popup-blocking')
            options.add_argument('--no-sandbox')
            options.add_argument('--disable-dev-shm-usage')
            options.add_argument('--disable-gpu')
            
            # Important: Prevent crashes
            options.add_argument('--disable-software-rasterizer')
            options.add_argument('--disable-extensions')
            
            # Language
            options.add_argument('--lang=en-US')
            
            # Preferences
            prefs = {
                'intl.accept_languages': 'en-US,en',
                'profile.default_content_setting_values.notifications': 2,
                'credentials_enable_service': False,
                'profile.password_manager_enabled': False
            }
            options.add_experimental_option('prefs', prefs)
            
            # Remove automation flags
            options.add_experimental_option('excludeSwitches', ['enable-automation', 'enable-logging'])
            options.add_experimental_option('useAutomationExtension', False)
            
            if self.headless:
                options.add_argument('--headless=new')
            
            # IMPORTANT: Use temp profile if default causes issues
            if self.use_profile:
                # Try to use existing profile, but with better path
                profile_dir = Path(__file__).parent.parent.parent / "chrome_profile_data"
                profile_dir.mkdir(parents=True, exist_ok=True)
                
                # Use a clean profile name
                profile_path = profile_dir / "Profile1"
                profile_path.mkdir(parents=True, exist_ok=True)
                
                options.add_argument(f'--user-data-dir={profile_dir}')
                options.add_argument('--profile-directory=Profile1')
                
                print(f"   Using profile: {profile_path}")
            else:
                print("   Using temporary profile (no data saved)")
            
            # Create service
            service = Service(ChromeDriverManager().install())
            
            # Add verbose logging for debugging
            service.log_path = "chromedriver.log"
            
            # Create driver
            self.driver = webdriver.Chrome(service=service, options=options)
            
            # Hide webdriver
            self.driver.execute_cdp_cmd('Network.setUserAgentOverride', {
                "userAgent": user_agent
            })
            
            self.driver.execute_script("""
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => undefined
                });
            """)
            
            self.driver.execute_script("""
                window.navigator.chrome = {
                    runtime: {},
                };
            """)
            
            print("✅ Browser created successfully!")
            print(f"   Chrome Version: {self.driver.capabilities.get('browserVersion', 'Unknown')}")
            
            return self.driver
            
        except Exception as e:
            print(f"❌ Error creating browser: {e}")
            print("\n🔧 Quick Fixes:")
            print("   1. Close ALL Chrome windows")
            print("   2. Restart your PC")
            print("   3. Try running script with no profile:")
            print("      browser = StealthBrowser(use_profile=False)")
            return None
    
    def human_like_delay(self, min_delay=2, max_delay=5):
        """Random delay"""
        delay = random.uniform(min_delay, max_delay)
        time.sleep(delay)
    
    def human_like_scroll(self, scroll_pause=0.5):
        """Scroll like human"""
        try:
            for i in range(3):
                scroll_amount = random.randint(300, 700)
                self.driver.execute_script(f"window.scrollBy(0, {scroll_amount});")
                time.sleep(scroll_pause)
                
                if random.random() < 0.3:
                    self.driver.execute_script(f"window.scrollBy(0, -{random.randint(50, 150)});")
                    time.sleep(0.5)
        
        except Exception as e:
            print(f"⚠️ Scroll error: {e}")
    
    def close(self):
        """Close browser"""
        if self.driver:
            try:
                self.driver.quit()
                print("✅ Browser closed")
            except Exception as e:
                print(f"⚠️ Close error: {e}")


# Test
if __name__ == "__main__":
    print("=" * 60)
    print("Testing Stealth Browser".center(60))
    print("=" * 60 + "\n")
    
    print("Choose option:")
    print("1. With profile (saves login)")
    print("2. Without profile (temporary)")
    
    choice = input("\nEnter 1 or 2 (default: 1): ").strip()
    
    use_profile = choice != "2"
    
    browser = StealthBrowser(headless=False, use_profile=use_profile)
    driver = browser.create_driver()
    
    if driver:
        try:
            print("\n🔍 Testing LinkedIn...")
            driver.get("https://www.linkedin.com")
            time.sleep(3)
            
            print(f"✅ Success! Current URL: {driver.current_url}")
            print("\n🎯 Browser is working!")
            
            print("\n" + "="*60)
            print("If you can see LinkedIn in the browser, it's working!")
            print("="*60)
            
            input("\nPress ENTER to close browser...")
            
        except Exception as e:
            print(f"❌ Test error: {e}")
        finally:
            browser.close()
    else:
        print("\n❌ Browser creation failed")
        print("\n💡 Try option 2 (without profile) next time")
    
    print("\n" + "=" * 60)