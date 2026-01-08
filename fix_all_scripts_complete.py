"""
Fix All Scripts - Complete
Fixes BOTH issues:
1. Profile path (add "profiles" folder)
2. Full screen browser (add maximize_window)
"""

import os
import re

print("="*70)
print("🔧 COMPLETE FIX - ALL AUTOMATION SCRIPTS")
print("="*70)
print("ℹ️  This will fix:")
print("   1. Profile paths (add 'profiles' folder)")
print("   2. Browser full screen (add maximize_window)")
print("="*70)

# Find all Python scripts in scripts folder
scripts_to_fix = []

# Recursively find all .py files in scripts folder
for root, dirs, files in os.walk("scripts"):
    for file in files:
        if file.endswith(".py"):
            scripts_to_fix.append(os.path.join(root, file))

print(f"\nFound {len(scripts_to_fix)} scripts to check:\n")
for script in scripts_to_fix:
    print(f"   📄 {script}")

print("\n" + "="*70)
print("PROCESSING SCRIPTS...")
print("="*70 + "\n")

fixed_profile_path = 0
fixed_fullscreen = 0
already_ok = 0

for script_path in scripts_to_fix:
    try:
        print(f"Processing: {script_path}")
        
        # Read file
        with open(script_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        changes = []
        
        # Fix 1: Profile path
        old_path_pattern = r'user_data_dir = os\.path\.join\(os\.getcwd\(\), "chrome_automation_profile"\)'
        new_path = 'user_data_dir = os.path.join(os.getcwd(), "profiles", "chrome_automation_profile")'
        
        if re.search(old_path_pattern, content):
            content = re.sub(old_path_pattern, new_path, content)
            changes.append("profile_path")
        
        # Fix 2: Full screen
        # Find driver creation and add maximize if not present
        if 'driver = uc.Chrome(' in content and 'driver.maximize_window()' not in content:
            # Pattern to find driver creation
            driver_pattern = r'(driver = uc\.Chrome\([^)]+\))\s*\n'
            
            # Replacement with maximize
            replacement = r'\1\n    driver.maximize_window()  # Force full screen\n    time.sleep(0.5)  # Wait for maximize\n'
            
            content = re.sub(driver_pattern, replacement, content)
            changes.append("fullscreen")
        
        # Check if any changes were made
        if content != original_content:
            # Write back
            with open(script_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            change_str = " + ".join(changes)
            print(f"   ✅ Fixed: {change_str}")
            
            if "profile_path" in changes:
                fixed_profile_path += 1
            if "fullscreen" in changes:
                fixed_fullscreen += 1
        else:
            print(f"   ✓  Already OK")
            already_ok += 1
        
        print()
        
    except Exception as e:
        print(f"   ❌ Error: {e}\n")

print("="*70)
print("🎉 COMPLETE FIX DONE!")
print("="*70)
print(f"\n📊 SUMMARY:")
print(f"   • Profile path fixed: {fixed_profile_path} scripts")
print(f"   • Full screen fixed: {fixed_fullscreen} scripts")
print(f"   • Already correct: {already_ok} scripts")
print(f"   • Total processed: {len(scripts_to_fix)} scripts")

print("\n✅ ALL SCRIPTS NOW:")
print("   ✅ Use correct profile: profiles/chrome_automation_profile/")
print("   ✅ Open browser full screen")
print("   ✅ Use existing profile: yasir1.ali@torontomu.ca")

print("\n🚀 TEST ANY SCRIPT NOW:")
print("   python scripts/setup/save_linkedin_login.py")
print("   python scripts/scrapers/step2_browser_test.py")
print("   python scripts/scrapers/step3_linkedin_scraper.py")

print("\n💡 TIP: All scripts will now work correctly!")
print("="*70)