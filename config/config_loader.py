import yaml
import os
from pathlib import Path

class Config:
    def __init__(self):
        self.config_path = Path(__file__).parent / "settings.yaml"
        self.config = self.load_config()
    
    def load_config(self):
        """Load configuration from YAML file"""
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            print(f"⚠️ Config file not found: {self.config_path}")
            return self.get_default_config()
    
    def get_default_config(self):
        """Return default configuration"""
        return {
            'job_search': {
                'platforms': ['linkedin'],
                'keywords': ['software engineer'],
                'location': 'Remote'
            },
            'rate_limits': {
                'applications_per_hour': 15,
                'applications_per_day': 100
            }
        }
    
    def get(self, key_path, default=None):
        """
        Get config value using dot notation
        Example: config.get('job_search.location')
        """
        keys = key_path.split('.')
        value = self.config
        
        try:
            for key in keys:
                value = value[key]
            return value
        except (KeyError, TypeError):
            return default
    
    def update(self, key_path, value):
        """Update config value"""
        keys = key_path.split('.')
        config = self.config
        
        for key in keys[:-1]:
            config = config.setdefault(key, {})
        
        config[keys[-1]] = value
        self.save_config()
    
    def save_config(self):
        """Save config back to file"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            yaml.dump(self.config, f, default_flow_style=False)

# Global config instance
config = Config()