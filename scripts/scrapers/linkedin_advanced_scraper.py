"""
Advanced LinkedIn Job Scraper
- Stealth mode with anti-detection
- Rate limiting
- AI-powered job matching
- Auto-apply capability
"""

import sys
from pathlib import Path
import time
import random
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from colorama import Fore, Style, init

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from scripts.bypass.stealth_browser import StealthBrowser
from scripts.bypass.rate_limiter import rate_limiter
from scripts.utils.job_data_manager import JobDataManager
from scripts.ai.resume_optimizer import ResumeOptimizer
from config.config_loader import config

init(autoreset=True)

class LinkedInScraper:
    """Advanced LinkedIn job scraper with stealth mode"""
    
    def __init__(self):
        self.browser = StealthBrowser(headless=False)
        self.driver = None
        self.data_manager = JobDataManager()
        self.resume_optimizer = ResumeOptimizer()
        
        # Get settings from config
        self.keywords = config.get('job_search.keywords', ['software engineer'])
        self.location = config.get('job_search.location', 'Remote')
        self.easy_apply_only = config.get('job_search.filters.easy_apply_only', True)
        
        # Statistics
        self.stats = {
            'jobs_found': 0,
            'jobs_saved': 0,
            'applications_sent': 0,
            'errors': 0
        }
    
    def initialize(self):
        """Initialize browser and login"""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{'LinkedIn Advanced Scraper'.center(60)}")
        print(f"{'='*60}{Style.RESET_ALL}\n")
        
        print(f"{Fore.YELLOW}⚙️  Initializing stealth browser...{Style.RESET_ALL}")
        self.driver = self.browser.create_driver()
        
        if not self.driver:
            print(f"{Fore.RED}❌ Failed to create browser{Style.RESET_ALL}")
            return False
        
        print(f"{Fore.GREEN}✓ Browser initialized{Style.RESET_ALL}")
        return True
    
    def login(self):
        """Login to LinkedIn (uses saved session)"""
        print(f"\n{Fore.YELLOW}🔐 Logging into LinkedIn...{Style.RESET_ALL}")
        
        try:
            self.driver.get("https://www.linkedin.com")
            self.browser.human_like_delay(3, 5)
            
            # Check if already logged in
            if "/feed" in self.driver.current_url or "/in/" in self.driver.current_url:
                print(f"{Fore.GREEN}✓ Already logged in!{Style.RESET_ALL}")
                return True
            
            # If not logged in, user needs to login manually
            print(f"\n{Fore.YELLOW}⚠️  Please login manually in the browser window{Style.RESET_ALL}")
            print(f"{Fore.CYAN}→ Enter your credentials and complete login")
            print(f"→ Press ENTER here once you're logged in...{Style.RESET_ALL}")
            input()
            
            # Verify login
            if "/feed" in self.driver.current_url or "/in/" in self.driver.current_url:
                print(f"{Fore.GREEN}✓ Login successful!{Style.RESET_ALL}")
                return True
            else:
                print(f"{Fore.RED}❌ Login failed{Style.RESET_ALL}")
                return False
                
        except Exception as e:
            print(f"{Fore.RED}❌ Login error: {e}{Style.RESET_ALL}")
            return False
    
    def search_jobs(self, keyword, location):
        """Search for jobs"""
        print(f"\n{Fore.CYAN}🔍 Searching: {keyword} in {location}{Style.RESET_ALL}")
        
        try:
            # Build search URL
            search_url = f"https://www.linkedin.com/jobs/search/?keywords={keyword.replace(' ', '%20')}"
            search_url += f"&location={location.replace(' ', '%20')}"
            
            # Add filters
            if self.easy_apply_only:
                search_url += "&f_AL=true"  # Easy Apply filter
            
            # Date posted filter
            date_filter = config.get('job_search.filters.date_posted', 'Past Week')
            if 'Past 24 hours' in date_filter:
                search_url += "&f_TPR=r86400"
            elif 'Past Week' in date_filter:
                search_url += "&f_TPR=r604800"
            
            self.driver.get(search_url)
            self.browser.human_like_delay(3, 5)
            
            # Scroll to load jobs
            self.browser.human_like_scroll()
            time.sleep(2)
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}❌ Search error: {e}{Style.RESET_ALL}")
            return False
    
    def extract_job_cards(self):
        """Extract all job cards from current page"""
        try:
            # Wait for job cards to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "job-card-container"))
            )
            
            job_cards = self.driver.find_elements(By.CLASS_NAME, "job-card-container")
            print(f"{Fore.GREEN}✓ Found {len(job_cards)} job cards{Style.RESET_ALL}")
            
            return job_cards
            
        except TimeoutException:
            print(f"{Fore.YELLOW}⚠️  No job cards found{Style.RESET_ALL}")
            return []
        except Exception as e:
            print(f"{Fore.RED}❌ Error extracting job cards: {e}{Style.RESET_ALL}")
            return []
    
    def extract_job_details(self, job_card):
        """Extract details from a single job card"""
        try:
            job_data = {
                'title': 'N/A',
                'company': 'N/A',
                'location': 'N/A',
                'posted_date': 'N/A',
                'easy_apply': False,
                'job_url': '',
                'platform': 'LinkedIn'
            }
            
            # Click on job card to load details
            job_card.click()
            self.browser.human_like_delay(1, 2)
            
            # Extract title
            try:
                title_elem = self.driver.find_element(By.CSS_SELECTOR, ".job-details-jobs-unified-top-card__job-title h1")
                job_data['title'] = title_elem.text.strip()
            except:
                try:
                    title_elem = job_card.find_element(By.CSS_SELECTOR, ".job-card-list__title")
                    job_data['title'] = title_elem.text.strip()
                except:
                    pass
            
            # Extract company
            try:
                company_elem = self.driver.find_element(By.CSS_SELECTOR, ".job-details-jobs-unified-top-card__company-name a")
                job_data['company'] = company_elem.text.strip()
            except:
                try:
                    company_elem = job_card.find_element(By.CSS_SELECTOR, ".job-card-container__primary-description")
                    job_data['company'] = company_elem.text.strip()
                except:
                    pass
            
            # Extract location
            try:
                location_elem = self.driver.find_element(By.CSS_SELECTOR, ".job-details-jobs-unified-top-card__bullet")
                job_data['location'] = location_elem.text.strip()
            except:
                try:
                    location_elem = job_card.find_element(By.CSS_SELECTOR, ".job-card-container__metadata-item")
                    job_data['location'] = location_elem.text.strip()
                except:
                    pass
            
            # Check Easy Apply
            try:
                easy_apply_btn = self.driver.find_element(By.CSS_SELECTOR, ".jobs-apply-button--top-card")
                if "Easy Apply" in easy_apply_btn.text:
                    job_data['easy_apply'] = True
            except:
                pass
            
            # Get job URL
            job_data['job_url'] = self.driver.current_url
            
            # Extract description for AI analysis
            try:
                desc_elem = self.driver.find_element(By.CSS_SELECTOR, ".jobs-description__content")
                job_data['description'] = desc_elem.text.strip()[:1000]  # First 1000 chars
            except:
                job_data['description'] = ''
            
            # Posted date
            try:
                date_elem = self.driver.find_element(By.CSS_SELECTOR, ".job-details-jobs-unified-top-card__posted-date")
                job_data['posted_date'] = date_elem.text.strip()
            except:
                pass
            
            return job_data
            
        except Exception as e:
            print(f"{Fore.RED}  ❌ Error extracting job details: {e}{Style.RESET_ALL}")
            return None
    
    def analyze_job_match(self, job_data):
        """Analyze job match score using AI"""
        if not job_data.get('description'):
            return 0
        
        try:
            # Use resume optimizer to analyze
            analysis = self.resume_optimizer.analyze_job_description(job_data['description'])
            
            # Simple scoring (you can customize this)
            score = 50  # Base score
            
            # Add points for matching skills
            if analysis['required_skills']:
                score += min(len(analysis['required_skills']) * 5, 30)
            
            # Add points for keywords
            if analysis['keywords']:
                score += min(len(analysis['keywords']) * 2, 20)
            
            return min(score, 100)
            
        except Exception as e:
            print(f"{Fore.YELLOW}  ⚠️  Match analysis error: {e}{Style.RESET_ALL}")
            return 0
    
    def apply_to_job(self, job_data):
        """Apply to job (Easy Apply only)"""
        if not job_data.get('easy_apply'):
            return False
        
        print(f"{Fore.CYAN}  📤 Attempting to apply...{Style.RESET_ALL}")
        
        try:
            # Click Easy Apply button
            easy_apply_btn = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".jobs-apply-button--top-card"))
            )
            easy_apply_btn.click()
            self.browser.human_like_delay(2, 3)
            
            # Handle multi-step application
            max_steps = 5
            for step in range(max_steps):
                try:
                    # Check if there's a "Next" button
                    next_btn = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Continue to next step']")
                    if next_btn and next_btn.is_enabled():
                        next_btn.click()
                        self.browser.human_like_delay(1, 2)
                        continue
                    
                    # Check if there's a "Review" button
                    review_btn = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Review your application']")
                    if review_btn and review_btn.is_enabled():
                        review_btn.click()
                        self.browser.human_like_delay(1, 2)
                        continue
                    
                    # Check if there's a "Submit" button
                    submit_btn = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Submit application']")
                    if submit_btn and submit_btn.is_enabled():
                        # Ask for confirmation before submitting
                        print(f"{Fore.YELLOW}  ⚠️  Ready to submit. Submit? (y/n): {Style.RESET_ALL}", end='')
                        confirm = input().lower()
                        
                        if confirm == 'y':
                            submit_btn.click()
                            self.browser.human_like_delay(2, 3)
                            print(f"{Fore.GREEN}  ✓ Application submitted!{Style.RESET_ALL}")
                            return True
                        else:
                            print(f"{Fore.YELLOW}  ⊘ Application skipped{Style.RESET_ALL}")
                            # Close modal
                            try:
                                close_btn = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='Dismiss']")
                                close_btn.click()
                            except:
                                pass
                            return False
                    
                    # If none of the above, break
                    break
                    
                except NoSuchElementException:
                    # No more buttons found
                    break
            
            # If we get here, application might need manual intervention
            print(f"{Fore.YELLOW}  ⚠️  Application requires manual steps{Style.RESET_ALL}")
            return False
            
        except Exception as e:
            print(f"{Fore.RED}  ❌ Application error: {e}{Style.RESET_ALL}")
            return False
    
    def scrape_and_apply(self, auto_apply=False):
        """Main scraping and application function"""
        print(f"\n{Fore.CYAN}🚀 Starting job scrape...{Style.RESET_ALL}")
        
        for keyword in self.keywords:
            # Check rate limit
            rate_limiter.wait_if_needed()
            
            # Search jobs
            if not self.search_jobs(keyword, self.location):
                continue
            
            # Get job cards
            job_cards = self.extract_job_cards()
            
            for i, job_card in enumerate(job_cards, 1):
                print(f"\n{Fore.CYAN}[{i}/{len(job_cards)}]{Style.RESET_ALL}")
                
                # Rate limiting
                if not rate_limiter.can_proceed():
                    print(f"{Fore.YELLOW}⏸️  Rate limit reached. Pausing...{Style.RESET_ALL}")
                    rate_limiter.wait_if_needed()
                
                # Extract job details
                job_data = self.extract_job_details(job_card)
                
                if not job_data:
                    continue
                
                print(f"{Fore.CYAN}  📋 {job_data['title']}")
                print(f"  🏢 {job_data['company']}")
                print(f"  📍 {job_data['location']}{Style.RESET_ALL}")
                
                # Analyze match
                match_score = self.analyze_job_match(job_data)
                job_data['match_score'] = match_score
                print(f"  {Fore.GREEN}🎯 Match Score: {match_score}%{Style.RESET_ALL}")
                
                # Save to database
                job_id = self.data_manager.add_job(job_data)
                if job_id:
                    self.stats['jobs_saved'] += 1
                
                # Record request for rate limiting
                rate_limiter.record_request()
                
                # Auto-apply if enabled and conditions met
                if auto_apply and job_data.get('easy_apply') and match_score >= 70:
                    if self.apply_to_job(job_data):
                        self.stats['applications_sent'] += 1
                        self.data_manager.mark_as_applied(job_id)
                
                self.stats['jobs_found'] += 1
                
                # Random delay between jobs
                self.browser.human_like_delay(2, 4)
        
        # Save data
        self.data_manager.save_to_excel()
        self.data_manager.log_activity('SCRAPING', f"Scraped {self.stats['jobs_found']} jobs")
    
    def print_summary(self):
        """Print scraping summary"""
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{'SCRAPING SUMMARY'.center(60)}")
        print(f"{'='*60}{Style.RESET_ALL}\n")
        
        print(f"{Fore.GREEN}✓ Jobs Found: {self.stats['jobs_found']}")
        print(f"✓ Jobs Saved: {self.stats['jobs_saved']}")
        print(f"✓ Applications Sent: {self.stats['applications_sent']}")
        
        if self.stats['errors'] > 0:
            print(f"{Fore.RED}✗ Errors: {self.stats['errors']}{Style.RESET_ALL}")
        
        # Rate limit stats
        rate_stats = rate_limiter.get_stats()
        print(f"\n{Fore.CYAN}Rate Limit Status:")
        print(f"  Hourly: {rate_stats['hourly_used']}/{rate_stats['hourly_limit']}")
        print(f"  Daily: {rate_stats['daily_used']}/{rate_stats['daily_limit']}{Style.RESET_ALL}")
        
        print("\n" + "="*60 + "\n")
    
    def close(self):
        """Clean up and close"""
        print(f"\n{Fore.YELLOW}🔒 Closing browser...{Style.RESET_ALL}")
        if self.browser:
            self.browser.close()
        print(f"{Fore.GREEN}✓ Done!{Style.RESET_ALL}\n")


def main():
    """Main execution"""
    scraper = LinkedInScraper()
    
    try:
        # Initialize
        if not scraper.initialize():
            return
        
        # Login
        if not scraper.login():
            print(f"{Fore.RED}❌ Login failed. Exiting.{Style.RESET_ALL}")
            return
        
        # Ask user for auto-apply
        print(f"\n{Fore.CYAN}Enable auto-apply for Easy Apply jobs with match score >= 70%?")
        print(f"(You will be asked to confirm each application)")
        print(f"(y/n): {Style.RESET_ALL}", end='')
        auto_apply = input().lower() == 'y'
        
        # Scrape and apply
        scraper.scrape_and_apply(auto_apply=auto_apply)
        
        # Print summary
        scraper.print_summary()
        
        # Generate report
        scraper.data_manager.generate_daily_report()
        
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}⚠️  Interrupted by user{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}❌ Fatal error: {e}{Style.RESET_ALL}")
    finally:
        scraper.close()


if __name__ == "__main__":
    main()