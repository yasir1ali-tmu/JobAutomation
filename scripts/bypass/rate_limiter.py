import time
from datetime import datetime, timedelta
from collections import deque
import json
from pathlib import Path

class RateLimiter:
    """Smart rate limiter to avoid detection"""
    
    def __init__(self, max_per_hour=15, max_per_day=100):
        self.max_per_hour = max_per_hour
        self.max_per_day = max_per_day
        
        # Queues to track requests
        self.hourly_requests = deque()
        self.daily_requests = deque()
        
        # State file
        self.state_file = Path(__file__).parent.parent.parent / "data" / "rate_limit_state.json"
        self.load_state()
    
    def can_proceed(self):
        """Check if we can make another request"""
        now = datetime.now()
        
        # Clean old requests
        self._clean_old_requests(now)
        
        # Check limits
        hourly_ok = len(self.hourly_requests) < self.max_per_hour
        daily_ok = len(self.daily_requests) < self.max_per_day
        
        return hourly_ok and daily_ok
    
    def wait_if_needed(self):
        """Wait if rate limit reached"""
        while not self.can_proceed():
            wait_time = self._calculate_wait_time()
            print(f"⏳ Rate limit reached. Waiting {wait_time} seconds...")
            time.sleep(wait_time)
    
    def record_request(self):
        """Record a new request"""
        now = datetime.now()
        
        self.hourly_requests.append(now)
        self.daily_requests.append(now)
        
        self.save_state()
    
    def _clean_old_requests(self, now):
        """Remove requests older than time windows"""
        # Remove hourly requests older than 1 hour
        one_hour_ago = now - timedelta(hours=1)
        while self.hourly_requests and self.hourly_requests[0] < one_hour_ago:
            self.hourly_requests.popleft()
        
        # Remove daily requests older than 24 hours
        one_day_ago = now - timedelta(days=1)
        while self.daily_requests and self.daily_requests[0] < one_day_ago:
            self.daily_requests.popleft()
    
    def _calculate_wait_time(self):
        """Calculate how long to wait"""
        now = datetime.now()
        
        if self.hourly_requests:
            oldest_hourly = self.hourly_requests[0]
            time_until_hourly_reset = (oldest_hourly + timedelta(hours=1) - now).total_seconds()
            
            if len(self.hourly_requests) >= self.max_per_hour:
                return max(60, time_until_hourly_reset)
        
        if self.daily_requests:
            oldest_daily = self.daily_requests[0]
            time_until_daily_reset = (oldest_daily + timedelta(days=1) - now).total_seconds()
            
            if len(self.daily_requests) >= self.max_per_day:
                return max(300, time_until_daily_reset)
        
        return 60  # Default 1 minute wait
    
    def get_stats(self):
        """Get current rate limit statistics"""
        now = datetime.now()
        self._clean_old_requests(now)
        
        return {
            'hourly_used': len(self.hourly_requests),
            'hourly_limit': self.max_per_hour,
            'hourly_remaining': self.max_per_hour - len(self.hourly_requests),
            'daily_used': len(self.daily_requests),
            'daily_limit': self.max_per_day,
            'daily_remaining': self.max_per_day - len(self.daily_requests)
        }
    
    def save_state(self):
        """Save state to file"""
        try:
            state = {
                'hourly_requests': [dt.isoformat() for dt in self.hourly_requests],
                'daily_requests': [dt.isoformat() for dt in self.daily_requests]
            }
            
            self.state_file.parent.mkdir(parents=True, exist_ok=True)
            
            with open(self.state_file, 'w') as f:
                json.dump(state, f, indent=2)
        
        except Exception as e:
            print(f"⚠️ Could not save rate limit state: {e}")
    
    def load_state(self):
        """Load state from file"""
        try:
            if self.state_file.exists():
                with open(self.state_file, 'r') as f:
                    state = json.load(f)
                
                self.hourly_requests = deque([
                    datetime.fromisoformat(dt) for dt in state.get('hourly_requests', [])
                ])
                self.daily_requests = deque([
                    datetime.fromisoformat(dt) for dt in state.get('daily_requests', [])
                ])
        
        except Exception as e:
            print(f"⚠️ Could not load rate limit state: {e}")

# Global rate limiter instance
rate_limiter = RateLimiter()