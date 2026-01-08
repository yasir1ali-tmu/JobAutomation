"""
Save LinkedIn Login to Profile: yasir1.ali@torontomu.ca
One-time setup - Login will be saved permanently
"""

import time
import os
import undetected_chromedriver as uc

print("="*70)
print("🔐 SAVE LINKEDIN LOGIN TO YOUR PROFILE")
print("="*70)
print("ℹ️  Profile: yasir1.ali@torontomu.ca")
print("ℹ️  This is ONE-TIME setup")
print("ℹ️  After this, all scripts will use saved login!")
print("="*70)

# Initialize browser with YOUR profile
print("\n[1/3] Opening Chrome with profile: yasir1.ali@torontomu.ca")
try:
    # Updated path after organization
    user_data_dir = os.path.join(os.getcwd(), "profiles", "chrome_automation_profile")
    
    # Check if profile exists
    profile_path = os.path.join(user_data_dir, "yasir1.ali@torontomu.ca")
    if os.path.exists(profile_path):
        print(f"✅ Found existing profile at: {user_data_dir}")
    else:
        print(f"ℹ️  Creating new profile at: {user_data_dir}")
    
    options = uc.ChromeOptions()
    options.add_argument(f'--user-data-dir={user_data_dir}')
    options.add_argument('--profile-directory=yasir1.ali@torontomu.ca')
    options.add_argument('--start-maximized')
    options.add_argument('--disable-blink-features=AutomationControlled')
    
    driver = uc.Chrome(options=options, use_subprocess=True)
    print("✅ Browser opened with YOUR profile!")
    print(f"✅ Using profile: yasir1.ali@torontomu.ca")
    
except Exception as e:
    print(f"❌ Failed to open browser: {e}")
    exit()

# Navigate to LinkedIn login
print("\n[2/3] Opening LinkedIn login page...")
try:
    driver.get("https://www.linkedin.com/login")
    time.sleep(3)
    print("✅ LinkedIn login page loaded!")
    
except Exception as e:
    print(f"❌ Navigation failed: {e}")
    driver.quit()
    exit()

# Pause for login
print("\n" + "="*70)
print("⏸️  PLEASE LOGIN NOW")
print("="*70)
print("📝 Steps to follow:")
print("   1. Enter email: yasir1.ali@torontomu.ca")
print("   2. Enter your password")
print("   3. Click 'Sign In'")
print("   4. Complete 2FA if prompted")
print("   5. Wait until you see LinkedIn feed/home")
print("\n⏰ You have 2 MINUTES (120 seconds) to complete login")
print("\n💾 Once logged in, your session will be SAVED!")
print("   Future scripts will automatically use this login!")
print("="*70)

# Wait for login
time.sleep(120)  # 2 minutes

# Verify login
print("\n[3/3] Verifying login...")
try:
    current_url = driver.current_url
    
    if "feed" in current_url or "mynetwork" in current_url:
        print("✅ LOGIN SUCCESSFUL!")
        print("✅ Your session is now SAVED in profile!")
    else:
        print("⚠️  You might still be on login page")
        print("ℹ️  Giving 30 more seconds...")
        time.sleep(30)
        
        current_url = driver.current_url
        if "feed" in current_url or "mynetwork" in current_url:
            print("✅ LOGIN SUCCESSFUL!")
        else:
            print("⚠️  Please make sure you're logged in")
    
except Exception as e:
    print(f"⚠️  Could not verify: {e}")

# Keep browser open
print("\n" + "="*70)
print("⏸️  BROWSER WILL STAY OPEN FOR 30 SECONDS")
print("="*70)
print("ℹ️  Use this time to:")
print("   • Verify you're logged in (see your profile?)")
print("   • Check LinkedIn feed is visible")
print("   • Confirm everything looks good")
print("\n⏰ Browser will close in 30 seconds...")
print("   (Or press Ctrl+C to keep it open)")
print("="*70)

try:
    time.sleep(30)
    driver.quit()
    print("\n✅ Browser closed!")
    
except KeyboardInterrupt:
    print("\n⏸️  Ctrl+C pressed - Browser stays open")
    print("📝 You can close it manually")

# Final summary
print("\n" + "="*70)
print("🎉 LOGIN SETUP COMPLETE!")
print("="*70)
print("\n📊 WHAT HAPPENED:")
print("✅ You logged into LinkedIn")
print("✅ Login saved in profile: yasir1.ali@torontomu.ca")
print("✅ Cookies and session stored")
print("\n💡 FROM NOW ON:")
print("   • All automation scripts will use THIS profile")
print("   • You'll be AUTOMATICALLY logged in")
print("   • No need to login again!")
print("\n📁 LOGIN DATA SAVED IN:")
print(f"   {os.path.join(user_data_dir, 'yasir1.ali@torontomu.ca')}")
print("\n🚀 NOW RUN: python step3_linkedin_scraper.py")
print("   (It will use your saved login automatically!)")
print("="*70)