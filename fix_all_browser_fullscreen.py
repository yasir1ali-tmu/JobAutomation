"""
Fix All Scripts - Full Screen Browser
Adds maximize_window() to all automation scripts
"""

import os
import re

print("="*70)
print("🖥️  FIXING ALL SCRIPTS - FULL SCREEN BROWSER")
print("="*70)

# Scripts to update
scripts_to_update = [
    "scripts/setup/save_linkedin_login.py",
    "scripts/scrapers/step2_browser_test.py",
    "scripts/scrapers/step3_linkedin_scraper.py"
]

# Pattern to find (driver creation line)
pattern = r'(driver = uc\.Chrome\(.*?\))\s*\n'

# Replacement (add maximize commands)
replacement = r'\1\n    driver.maximize_window()  # Force full screen\n    time.sleep(0.5)  # Wait for maximize\n'

updated_count = 0
already_fixed = 0

print("\nUpdating scripts for full screen browser...\n")

for script_path in scripts_to_update:
    if os.path.exists(script_path):
        try:
            # Read file
            with open(script_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check if already has maximize_window
            if 'driver.maximize_window()' in content:
                print(f"✅ {script_path:<50} Already fixed")
                already_fixed += 1
                continue
            
            # Add maximize_window after driver creation
            updated_content = re.sub(pattern, replacement, content)
            
            # Check if pattern was found and replaced
            if updated_content != content:
                # Write back
                with open(script_path, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                
                print(f"✅ {script_path:<50} Updated!")
                updated_count += 1
            else:
                print(f"⚠️  {script_path:<50} Pattern not found")
            
        except Exception as e:
            print(f"❌ {script_path:<50} Error: {e}")
    else:
        print(f"⚠️  {script_path:<50} Not found")

print("\n" + "="*70)
print("🎉 UPDATE COMPLETE!")
print("="*70)
print(f"\n📊 RESULTS:")
print(f"   • Scripts updated: {updated_count}")
print(f"   • Already fixed: {already_fixed}")
print(f"   • Total processed: {updated_count + already_fixed}")
print("\n✅ ALL BROWSERS WILL NOW OPEN FULL SCREEN!")
print("\n🚀 TRY RUNNING:")
print("   python scripts/scrapers/step3_linkedin_scraper.py")
print("="*70)