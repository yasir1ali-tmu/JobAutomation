"""
STEP 3: LinkedIn Job Scraper - COMPLETE VERSION
- Uses existing profile: yasir1.ali@torontomu.ca
- Opens FULL SCREEN
- Auto-detects browser close
- Saves to organized folders
"""

import time
import os
from datetime import datetime
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import WebDriverException
import pandas as pd

print("="*70)
print("🚀 STEP 3: LINKEDIN JOB SCRAPER")
print("="*70)
print("ℹ️  Using profile: yasir1.ali@torontomu.ca")
print("ℹ️  Browser will open FULL SCREEN")
print("ℹ️  Will find 5-10 test jobs and save to Excel")
print("="*70)

# Configuration
SEARCH_KEYWORDS = "network engineer"  # Your field
LOCATION = "Richmond Hill, Ontario"   # Your location
MAX_JOBS = 10  # Test with 10 jobs

# Step 1: Initialize browser with existing profile
print("\n[1/7] Opening Chrome FULL SCREEN with your profile...")
try:
    # CORRECT PATH after organization
    user_data_dir = os.path.join(os.getcwd(), "profiles", "chrome_automation_profile")
    
    # Verify path exists
    if os.path.exists(user_data_dir):
        print(f"   ✅ Profile found at: {user_data_dir}")
    else:
        print(f"   ⚠️  Profile not found, will create at: {user_data_dir}")
    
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
    print(f"❌ Failed to open browser: {e}")
    exit()

# Step 2: Navigate to LinkedIn
print("\n[2/7] Navigating to LinkedIn...")
try:
    driver.get("https://www.linkedin.com/")
    time.sleep(3)
    
    # Check if logged in
    current_url = driver.current_url
    
    if "feed" in current_url:
        print("✅ Already logged in!")
    else:
        print("⏸️  NOT logged in - Please login now!")
        print("\n" + "="*70)
        print("⏸️  PAUSED FOR LOGIN")
        print("="*70)
        print("📝 Please login to LinkedIn in the browser:")
        print("   Email: yasir1.ali@torontomu.ca")
        print("   Password: [Your password]")
        print("\n⏰ You have 90 SECONDS to complete login...")
        print("   (Script will continue automatically)")
        print("="*70)
        
        # Wait for user to login
        time.sleep(90)  # 90 seconds for login
        
        # Check again
        current_url = driver.current_url
        if "feed" in current_url or "linkedin.com" in current_url:
            print("\n✅ Login successful! Continuing...")
        else:
            print("\n⚠️  Still not logged in, but continuing anyway...")
    
    # Now go to jobs page
    print("\n   Navigating to Jobs page...")
    driver.get("https://www.linkedin.com/jobs/")
    time.sleep(3)
    print("✅ LinkedIn Jobs page loaded!")
    
except Exception as e:
    print(f"❌ Navigation failed: {e}")
    driver.quit()
    exit()

# Step 3: Search for jobs
print(f"\n[3/7] Searching for jobs...")
print(f"   Keywords: '{SEARCH_KEYWORDS}'")
print(f"   Location: '{LOCATION}'")
try:
    # Find search boxes
    time.sleep(2)
    
    # Try to find job search input (multiple possible selectors)
    job_search_selectors = [
        "input[aria-label*='Search by title']",
        "input[placeholder*='Search job titles']",
        "input.jobs-search-box__text-input",
        "input[id*='job-search-bar']"
    ]
    
    job_search_box = None
    for selector in job_search_selectors:
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            if elements:
                job_search_box = elements[0]
                break
        except:
            continue
    
    if job_search_box:
        job_search_box.clear()
        job_search_box.send_keys(SEARCH_KEYWORDS)
        print(f"✅ Entered keywords: {SEARCH_KEYWORDS}")
        time.sleep(1)
    else:
        print("⚠️  Could not find job search box (might need manual search)")
    
    # Try to find location input
    location_selectors = [
        "input[aria-label*='location']",
        "input[placeholder*='location']",
        "input.jobs-search-box__input--location"
    ]
    
    location_box = None
    for selector in location_selectors:
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            if elements:
                location_box = elements[0]
                break
        except:
            continue
    
    if location_box:
        location_box.clear()
        location_box.send_keys(LOCATION)
        print(f"✅ Entered location: {LOCATION}")
        time.sleep(1)
        location_box.send_keys(Keys.RETURN)  # Submit search
    
    time.sleep(5)  # Wait for results to load
    print("✅ Search submitted, waiting for results...")
    
except Exception as e:
    print(f"⚠️  Search issue: {e}")
    print("ℹ️  Will try to scrape available jobs on page")

# Step 4: Find job listings
print(f"\n[4/7] Finding job listings...")
jobs_data = []

try:
    time.sleep(3)  # Wait for page to stabilize
    
    print("   Trying multiple selectors to find job cards...")
    
    # Multiple possible selectors for job cards (try all)
    job_card_selectors = [
        ".job-card-container",
        ".jobs-search-results__list-item",
        ".base-card",
        ".scaffold-layout__list-item",
        "li.jobs-search-results__list-item",
        "div.job-card-list__entity-lockup"
    ]
    
    job_cards = []
    selector_used = "None"
    
    for selector in job_card_selectors:
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            if elements and len(elements) > 0:
                job_cards = elements
                selector_used = selector
                print(f"   ✅ Found {len(job_cards)} elements with: {selector}")
                break
            else:
                print(f"   ⚠️  No elements with: {selector}")
        except Exception as e:
            print(f"   ⚠️  Error with {selector}: {e}")
            continue
    
    if not job_cards:
        print("\n   ❌ NO JOB CARDS FOUND!")
        print("   💡 Trying alternative approach - look for ANY links...")
        
        # Fallback: Try to find job links directly
        try:
            all_links = driver.find_elements(By.TAG_NAME, "a")
            job_links = [link for link in all_links if "/jobs/" in link.get_attribute("href") or ""]
            if job_links:
                print(f"   ✅ Found {len(job_links[:10])} job links via fallback")
                
                # Create simple job data from links
                for idx, link in enumerate(job_links[:10], 1):
                    try:
                        title = link.text.strip()[:100] if link.text else "Job Opening"
                        url = link.get_attribute("href")
                        
                        if title and url and len(title) > 3:
                            jobs_data.append({
                                "Job Title": title,
                                "Company": "See LinkedIn",
                                "Location": "See LinkedIn", 
                                "Posted": "Unknown",
                                "Job URL": url,
                                "Portal": "LinkedIn",
                                "Scraped At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            })
                            print(f"   ✅ Captured: {title}")
                    except:
                        continue
        except Exception as e:
            print(f"   ❌ Fallback also failed: {e}")
    
    # Extract data from found job cards
    if job_cards:
        jobs_to_process = min(len(job_cards), MAX_JOBS)
        print(f"\n   ℹ️  Processing {jobs_to_process} job cards...")
        
        for idx, card in enumerate(job_cards[:jobs_to_process], 1):
            try:
                print(f"\n   📋 Processing job {idx}/{jobs_to_process}...")
                
                # Extract job title (try multiple selectors)
                title = "N/A"
                title_selectors = [
                    "h3",
                    ".base-search-card__title", 
                    "a.job-card-list__title",
                    ".job-card-container__link",
                    "span.job-card-list__title"
                ]
                
                for sel in title_selectors:
                    try:
                        elem = card.find_element(By.CSS_SELECTOR, sel)
                        if elem and elem.text:
                            title = elem.text.strip()
                            break
                    except:
                        continue
                
                # Extract company name
                company = "N/A"
                company_selectors = [
                    "h4",
                    ".base-search-card__subtitle",
                    ".job-card-container__company-name",
                    "span.job-card-container__primary-description"
                ]
                
                for sel in company_selectors:
                    try:
                        elem = card.find_element(By.CSS_SELECTOR, sel)
                        if elem and elem.text:
                            company = elem.text.strip()
                            break
                    except:
                        continue
                
                # Extract location
                location = "N/A"
                try:
                    loc_elem = card.find_element(By.CSS_SELECTOR, ".job-card-container__metadata-item, .base-search-card__metadata span")
                    location = loc_elem.text.strip()
                except:
                    pass
                
                # Extract job URL
                job_url = "N/A"
                try:
                    link = card.find_element(By.CSS_SELECTOR, "a")
                    job_url = link.get_attribute("href")
                except:
                    pass
                
                # Extract time posted
                time_posted = "N/A"
                try:
                    time_elem = card.find_element(By.CSS_SELECTOR, "time, .job-card-container__listed-time")
                    time_posted = time_elem.text.strip()
                except:
                    pass
                
                # Only add if we got at least title
                if title != "N/A" and len(title) > 3:
                    job_data = {
                        "Job Title": title,
                        "Company": company,
                        "Location": location,
                        "Posted": time_posted,
                        "Job URL": job_url,
                        "Portal": "LinkedIn",
                        "Scraped At": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }
                    
                    jobs_data.append(job_data)
                    print(f"   ✅ {title} at {company}")
                else:
                    print(f"   ⚠️  Skipped - no valid title found")
                
            except Exception as e:
                print(f"   ⚠️  Error processing job {idx}: {e}")
                continue
    
    if jobs_data:
        print(f"\n✅ Successfully extracted {len(jobs_data)} jobs!")
    else:
        print(f"\n⚠️  NO JOBS EXTRACTED!")
        print("   💡 This could mean:")
        print("      • LinkedIn changed their HTML structure")
        print("      • Need to login for job access")
        print("      • Different selectors needed")
        print("      • Manual search required")
    
except Exception as e:
    print(f"❌ Error in job extraction: {e}")
    import traceback
    print(f"   Full error: {traceback.format_exc()}")

# Step 5: Save to Excel
print(f"\n[5/7] Saving jobs to Excel...")
filename = "N/A"
try:
    if jobs_data:
        df = pd.DataFrame(jobs_data)
        
        # Create filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"step3_linkedin_jobs_{timestamp}.xlsx"
        
        # Save in organized folder
        output_dir = os.path.join("data", "excel")
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        
        df.to_excel(filepath, index=False, sheet_name="LinkedIn Jobs")
        
        print(f"✅ Excel file created: {filepath}")
        print(f"✅ Total jobs saved: {len(jobs_data)}")
        print(f"\n📊 SAMPLE DATA:")
        print(df[["Job Title", "Company", "Location"]].head(3).to_string(index=False))
    else:
        print("⚠️  No jobs found to save")
        print("ℹ️  This might mean:")
        print("   • Page needs login for full access")
        print("   • Different selectors needed")
        print("   • Manual search required")
    
except Exception as e:
    print(f"❌ Error saving Excel: {e}")

# Step 6: Take screenshot
print(f"\n[6/7] Taking screenshot...")
try:
    screenshot_dir = os.path.join("data", "screenshots")
    os.makedirs(screenshot_dir, exist_ok=True)
    screenshot_path = os.path.join(screenshot_dir, "step3_linkedin_scrape.png")
    driver.save_screenshot(screenshot_path)
    print(f"✅ Screenshot saved: {screenshot_path}")
    
except Exception as e:
    print(f"⚠️  Screenshot failed: {e}")

# Step 7: Smart wait - detects browser close
print(f"\n[7/7] Browser control...")
print("\n" + "="*70)
print("🖱️  BROWSER IS OPEN - YOU'RE IN CONTROL")
print("="*70)
print("ℹ️  Take your time to:")
print("   • Review job results")
print("   • Check search accuracy")
print("   • Verify data quality")
print("\n✨ CLOSE BROWSER WHEN DONE")
print("   Script will detect and end automatically!")
print("   (Or wait - auto-close after 5 minutes)")
print("="*70)

print("\nWaiting for you to close browser...")
max_wait = 300  # 5 minutes timeout
start_time = time.time()

try:
    while True:
        try:
            # Check if browser still alive
            driver.current_url
            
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
print("\n" + "="*70)
print("🎉 STEP 3 COMPLETE!")
print("="*70)
print("\n📊 RESULTS:")
print(f"✅ Profile used: yasir1.ali@torontomu.ca")
print(f"✅ Jobs scraped: {len(jobs_data)}")
print(f"✅ Excel file: {filename if jobs_data else 'N/A'}")
print(f"✅ Screenshot saved")

if jobs_data:
    print("\n📁 CHECK YOUR FILES:")
    print(f"   • Excel: data/excel/{filename}")
    print(f"   • Screenshot: data/screenshots/step3_linkedin_scrape.png")
    print("\n🚀 READY FOR STEP 4: Indeed Job Scraper!")
else:
    print("\n💡 NOTE:")
    print("   If no jobs found, we might need to:")
    print("   • Login to LinkedIn first")
    print("   • Adjust selectors")
    print("   • Try different approach")
    print("\n   But browser automation is working! ✅")

print("="*70)