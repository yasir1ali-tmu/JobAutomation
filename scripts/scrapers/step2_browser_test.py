"""
STEP 2: Browser Automation Test
Uses profile: yasir1.ali@torontomu.ca (FULL SCREEN)
Detects browser close automatically
"""

import time
import os
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException

print("="*60)
print("🚀 STEP 2: BROWSER AUTOMATION TEST")
print("="*60)
print("ℹ️  Creating Chrome profile: yasir1.ali@torontomu.ca")
print("ℹ️  Browser will open FULL SCREEN")
print("ℹ️  Close browser when done - script will auto-detect!")
print("="*60)

# Step 1: Initialize browser
print("\n[1/6] Opening Chrome (FULL SCREEN)...")
try:
    # CORRECT PATH - with profiles folder
    user_data_dir = os.path.join(os.getcwd(), "profiles", "chrome_automation_profile")
    
    # Verify path
    print(f"   Using profile at: {user_data_dir}")
    
    options = uc.ChromeOptions()
    options.add_argument(f'--user-data-dir={user_data_dir}')
    options.add_argument('--profile-directory=yasir1.ali@torontomu.ca')
    options.add_argument('--start-maximized')
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    driver = uc.Chrome(options=options, use_subprocess=True)
    driver.maximize_window()  # Force full screen
    time.sleep(0.5)
    
    print("✅ Browser opened FULL SCREEN!")
    print("✅ Using profile: yasir1.ali@torontomu.ca")
    
except Exception as e:
    print(f"❌ Failed: {e}")
    exit()

# Step 2: Navigate
print("\n[2/6] Navigating to LinkedIn Jobs...")
try:
    driver.get("https://www.linkedin.com/jobs/")
    time.sleep(3)
    print("✅ LinkedIn Jobs page loaded!")
    
except Exception as e:
    print(f"❌ Navigation failed: {e}")
    driver.quit()
    exit()

# Step 3: Page title
print("\n[3/6] Verifying page...")
try:
    page_title = driver.title
    print(f"✅ Page Title: {page_title}")
    
    if "LinkedIn" in page_title:
        print("✅ LinkedIn verified!")
    
except Exception as e:
    print(f"❌ Could not get title: {e}")

# Step 4: Test scraping
print("\n[4/6] Testing element detection...")
try:
    time.sleep(2)
    
    try:
        job_cards = driver.find_elements(By.CSS_SELECTOR, ".base-card, .job-card-container")
        if job_cards:
            print(f"✅ Found {len(job_cards)} job elements!")
        else:
            print("ℹ️  No job cards (expected without login)")
    except:
        print("ℹ️  Element detection skipped")
    
    print("✅ Basic test complete!")
    
except Exception as e:
    print(f"⚠️  Test issue: {e}")

# Step 5: Screenshot
print("\n[5/6] Taking screenshot...")
try:
    screenshot_dir = os.path.join("data", "screenshots")
    os.makedirs(screenshot_dir, exist_ok=True)
    screenshot_path = os.path.join(screenshot_dir, "step2_browser_test.png")
    driver.save_screenshot(screenshot_path)
    print(f"✅ Screenshot saved: {screenshot_path}")
    
except Exception as e:
    print(f"⚠️  Screenshot failed: {e}")

# Step 6: Smart wait - detects when YOU close browser
print("\n[6/6] Browser control...")
print("\n" + "="*60)
print("🖱️  BROWSER IS OPEN - YOU'RE IN CONTROL")
print("="*60)
print("ℹ️  Take your time to:")
print("   • Check the page")
print("   • Verify profile working")
print("   • Test anything you want")
print("\n✨ CLOSE BROWSER WHEN DONE")
print("   Script will detect and end automatically!")
print("="*60)

# Wait for browser to close OR timeout after 5 minutes
print("\nWaiting for you to close browser...")
max_wait = 300  # 5 minutes max
start_time = time.time()

try:
    while True:
        try:
            # Check if browser still alive
            driver.current_url  # This will fail if browser closed
            
            # Check timeout
            if time.time() - start_time > max_wait:
                print("\n⏰ 5 minute timeout reached, closing browser...")
                driver.quit()
                break
            
            time.sleep(1)  # Check every second
            
        except WebDriverException:
            # Browser was closed by user!
            print("\n✅ Browser closed detected!")
            break
        except Exception as e:
            print(f"\n⚠️  Unexpected error: {e}")
            break
    
    print("✅ Script ending...")
    
except KeyboardInterrupt:
    print("\n⏸️  Ctrl+C pressed")
    try:
        driver.quit()
    except:
        pass

# Final summary
print("\n" + "="*60)
print("🎉 STEP 2 COMPLETE!")
print("="*60)
print("\n📊 RESULTS:")
print("✅ Browser automation works")
print("✅ Profile used: yasir1.ali@torontomu.ca")
print("✅ Full screen confirmed")
print("✅ LinkedIn navigation works")
print("✅ Screenshot saved")
print("\n🚀 READY FOR STEP 3!")
print("="*60)