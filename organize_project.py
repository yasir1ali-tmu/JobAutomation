"""
Organize Project Structure
Creates organized folders and moves files to proper locations
"""

import os
import shutil
from pathlib import Path

print("="*70)
print("📁 ORGANIZING PROJECT STRUCTURE")
print("="*70)

# Define folder structure
folders = {
    "config": "Configuration files",
    "data": {
        "excel": "Excel output files",
        "screenshots": "Screenshots",
        "logs": "Log files"
    },
    "scripts": {
        "setup": "Setup and installation scripts",
        "scrapers": "Job scraping scripts",
        "utils": "Utility functions"
    },
    "profiles": "Chrome automation profiles",
    "output": {
        "daily": "Daily job applications",
        "archive": "Archived data"
    }
}

def create_folder_structure():
    """Create organized folder structure"""
    print("\n[1/3] Creating folder structure...")
    
    created_folders = []
    
    def create_nested_folders(base_path, structure):
        for folder, description in structure.items():
            folder_path = os.path.join(base_path, folder)
            
            if isinstance(description, dict):
                # Nested folders
                os.makedirs(folder_path, exist_ok=True)
                created_folders.append((folder_path, f"{folder}/ (parent)"))
                create_nested_folders(folder_path, description)
            else:
                # Leaf folder
                os.makedirs(folder_path, exist_ok=True)
                created_folders.append((folder_path, description))
    
    create_nested_folders(".", folders)
    
    print(f"✅ Created {len(created_folders)} folders:")
    for path, desc in created_folders:
        print(f"   📁 {path:<40} # {desc}")

def move_existing_files():
    """Move existing files to organized locations"""
    print("\n[2/3] Organizing existing files...")
    
    moves = []
    
    # Move test/setup scripts
    setup_scripts = [
        "test_installation.py",
        "save_linkedin_login.py"
    ]
    
    for script in setup_scripts:
        if os.path.exists(script):
            dest = os.path.join("scripts", "setup", script)
            shutil.move(script, dest)
            moves.append((script, dest))
    
    # Move step scripts (browser test, scrapers)
    step_scripts = [
        "step2_browser_test.py",
        "step3_linkedin_scraper.py"
    ]
    
    for script in step_scripts:
        if os.path.exists(script):
            dest = os.path.join("scripts", "scrapers", script)
            shutil.move(script, dest)
            moves.append((script, dest))
    
    # Move screenshots
    screenshot_files = [f for f in os.listdir(".") if f.endswith(".png")]
    for screenshot in screenshot_files:
        dest = os.path.join("data", "screenshots", screenshot)
        shutil.move(screenshot, dest)
        moves.append((screenshot, dest))
    
    # Move Excel files
    excel_files = [f for f in os.listdir(".") if f.endswith(".xlsx")]
    for excel in excel_files:
        dest = os.path.join("data", "excel", excel)
        shutil.move(excel, dest)
        moves.append((excel, dest))
    
    # Move Chrome profile folder
    if os.path.exists("chrome_automation_profile"):
        dest = os.path.join("profiles", "chrome_automation_profile")
        if os.path.exists(dest):
            shutil.rmtree(dest)
        shutil.move("chrome_automation_profile", dest)
        moves.append(("chrome_automation_profile", dest))
    
    print(f"✅ Organized {len(moves)} files/folders:")
    for src, dest in moves:
        print(f"   📄 {src:<35} → {dest}")

def create_readme():
    """Create README file explaining structure"""
    print("\n[3/3] Creating documentation...")
    
    readme_content = """# Job Automation System - Project Structure

## 📁 Folder Organization

### `/config/`
Configuration files for automation settings
- API keys (if needed)
- Job search preferences
- Location filters
- User credentials (encrypted)

### `/data/`
All output data files

#### `/data/excel/`
Excel files with job applications data
- Daily exports
- Job listings
- Application tracking

#### `/data/screenshots/`
Screenshots for verification and debugging
- Test screenshots
- Error captures
- Success confirmations

#### `/data/logs/`
Log files for system monitoring
- Application logs
- Error logs
- Success/failure tracking

### `/scripts/`
All Python scripts organized by function

#### `/scripts/setup/`
Setup and installation scripts
- `test_installation.py` - Test all dependencies
- `save_linkedin_login.py` - Save LinkedIn session

#### `/scripts/scrapers/`
Job scraping scripts
- `step2_browser_test.py` - Browser automation test
- `step3_linkedin_scraper.py` - LinkedIn job scraper
- `step4_indeed_scraper.py` - Indeed job scraper (coming soon)

#### `/scripts/utils/`
Utility functions and helpers
- Common functions
- Data processing
- Excel generators

### `/profiles/`
Chrome automation profiles
- Separate browser profiles for automation
- Saved login sessions
- Browser data and cookies

### `/output/`
Final output and archives

#### `/output/daily/`
Daily application reports
- Today's applications
- Current week data

#### `/output/archive/`
Historical data
- Previous months
- Backup files

### `/venv/`
Python virtual environment (not included in repo)

---

## 🚀 Quick Start

1. Install dependencies: `pip install -r requirements.txt`
2. Save LinkedIn login: `python scripts/setup/save_linkedin_login.py`
3. Run scraper: `python scripts/scrapers/step3_linkedin_scraper.py`

## 📊 Output Files

All Excel files saved in: `/data/excel/`
All screenshots saved in: `/data/screenshots/`
Daily reports saved in: `/output/daily/`

---

Generated by Job Automation System
"""
    
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    
    print("✅ Created README.md with project documentation")

def create_gitignore():
    """Create .gitignore file"""
    
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# Project specific
/profiles/
/data/logs/*.log
/data/excel/*.xlsx
/data/screenshots/*.png
/config/*.json
*.db

# OS
.DS_Store
Thumbs.db
desktop.ini

# IDE
.vscode/
.idea/
*.swp
*.swo

# Backup files
*.bak
*.tmp
"""
    
    with open(".gitignore", "w", encoding="utf-8") as f:
        f.write(gitignore_content)
    
    print("✅ Created .gitignore file")

def create_config_template():
    """Create configuration template"""
    
    config_content = """{
    "user": {
        "email": "yasir1.ali@torontomu.ca",
        "name": "Yasir Ali",
        "location": "Richmond Hill, Ontario"
    },
    "job_search": {
        "keywords": ["network engineer", "network administrator", "IT support"],
        "locations": ["Richmond Hill", "Aurora", "Vaughan"],
        "job_types": ["part-time", "co-op", "internship"],
        "daily_limit": 30
    },
    "schedule": {
        "work_availability": {
            "monday_thursday": "6:00 AM - 2:00 PM",
            "friday_sunday": "Any time"
        }
    },
    "portals": {
        "linkedin": true,
        "indeed": true,
        "glassdoor": false
    }
}
"""
    
    config_path = os.path.join("config", "settings_template.json")
    with open(config_path, "w", encoding="utf-8") as f:
        f.write(config_content)
    
    print("✅ Created config/settings_template.json")

# Main execution
def main():
    try:
        create_folder_structure()
        move_existing_files()
        create_readme()
        create_gitignore()
        create_config_template()
        
        print("\n" + "="*70)
        print("🎉 PROJECT ORGANIZED SUCCESSFULLY!")
        print("="*70)
        
        print("\n📊 NEW STRUCTURE:")
        print("""
JobAutomation/
├── 📁 config/              # Settings and configuration
├── 📁 data/
│   ├── 📁 excel/          # Excel outputs
│   ├── 📁 screenshots/    # Screenshots
│   └── 📁 logs/           # Log files
├── 📁 scripts/
│   ├── 📁 setup/          # Setup scripts
│   ├── 📁 scrapers/       # Job scrapers
│   └── 📁 utils/          # Utilities
├── 📁 profiles/           # Chrome profiles
├── 📁 output/
│   ├── 📁 daily/          # Daily reports
│   └── 📁 archive/        # Archives
├── 📁 venv/               # Virtual environment
├── 📄 README.md           # Documentation
├── 📄 .gitignore          # Git ignore rules
└── 📄 requirements.txt    # Dependencies
        """)
        
        print("\n💡 IMPORTANT UPDATES:")
        print("   • All scripts moved to /scripts/ folder")
        print("   • Run scripts with new paths:")
        print("     python scripts/setup/save_linkedin_login.py")
        print("     python scripts/scrapers/step3_linkedin_scraper.py")
        print("\n✅ Check README.md for complete documentation!")
        print("="*70)
        
    except Exception as e:
        print(f"\n❌ Error during organization: {e}")
        print("⚠️  Some files might not have been moved")
        print("ℹ️  You can run this script again safely")

if __name__ == "__main__":
    main()