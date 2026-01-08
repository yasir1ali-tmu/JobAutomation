"""
Debug - Check Step 3 Results
"""

import os
import pandas as pd

print("="*60)
print("🔍 DEBUGGING STEP 3 RESULTS")
print("="*60)

# Check if data folder exists
data_folder = "data"
excel_folder = os.path.join("data", "excel")
screenshot_folder = os.path.join("data", "screenshots")

print("\n📁 FOLDER CHECK:")
print(f"   data/ exists: {os.path.exists(data_folder)}")
print(f"   data/excel/ exists: {os.path.exists(excel_folder)}")
print(f"   data/screenshots/ exists: {os.path.exists(screenshot_folder)}")

# Check for Excel files
if os.path.exists(excel_folder):
    excel_files = [f for f in os.listdir(excel_folder) if f.endswith('.xlsx')]
    print(f"\n📊 EXCEL FILES FOUND: {len(excel_files)}")
    for file in excel_files:
        filepath = os.path.join(excel_folder, file)
        size = os.path.getsize(filepath)
        print(f"   📄 {file} ({size} bytes)")
else:
    print("\n❌ Excel folder doesn't exist!")

# Check for screenshots
if os.path.exists(screenshot_folder):
    screenshots = [f for f in os.listdir(screenshot_folder) if f.endswith('.png')]
    print(f"\n📸 SCREENSHOTS FOUND: {len(screenshots)}")
    for file in screenshots:
        print(f"   🖼️  {file}")
else:
    print("\n❌ Screenshot folder doesn't exist!")

# Test pandas
print("\n🧪 TESTING PANDAS:")
try:
    import pandas as pd
    print("   ✅ Pandas working!")
    
    # Test creating Excel
    test_data = {"Test": ["Job 1", "Job 2", "Job 3"]}
    df = pd.DataFrame(test_data)
    test_file = os.path.join("data", "excel", "test.xlsx")
    df.to_excel(test_file, index=False)
    print(f"   ✅ Test Excel created: {test_file}")
    
except Exception as e:
    print(f"   ❌ Pandas error: {e}")

print("\n" + "="*60)
print("🎯 NEXT STEPS:")
print("   1. Check terminal output from Step 3")
print("   2. Re-run Step 3 and watch for errors")
print("   3. Share terminal output if issue persists")
print("="*60)