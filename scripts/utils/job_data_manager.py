import pandas as pd
from pathlib import Path
from datetime import datetime
import json
import os

class JobDataManager:
    """Manage job application data"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent.parent.parent
        self.data_dir = self.project_root / "data"
        self.excel_dir = self.data_dir / "excel"
        self.logs_dir = self.data_dir / "logs"
        
        # Create directories
        self.excel_dir.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        
        self.current_date = datetime.now().strftime("%Y-%m-%d")
        self.excel_file = self.excel_dir / f"job_applications_{self.current_date}.xlsx"
        
        # Initialize dataframe
        self.df = self.load_or_create_dataframe()
    
    def load_or_create_dataframe(self):
        """Load existing data or create new dataframe"""
        if self.excel_file.exists():
            try:
                df = pd.read_excel(self.excel_file)
                print(f"✅ Loaded existing data: {len(df)} jobs")
                return df
            except Exception as e:
                print(f"⚠️ Error loading file: {e}")
        
        # Create new dataframe
        df = pd.DataFrame(columns=[
            'Job_ID',
            'Job_Title',
            'Company',
            'Location',
            'Salary',
            'Job_Type',
            'Experience_Level',
            'Posted_Date',
            'Application_Date',
            'Status',
            'Match_Score',
            'Job_URL',
            'Company_URL',
            'Description',
            'Required_Skills',
            'Applied',
            'Easy_Apply',
            'Platform',
            'Notes'
        ])
        
        print("✅ Created new dataframe")
        return df
    
    def add_job(self, job_data):
        """Add new job to database"""
        try:
            # Generate unique ID
            job_id = f"{job_data.get('Platform', 'UNK')}_{datetime.now().strftime('%Y%m%d%H%M%S')}"
            
            # Prepare data
            new_row = {
                'Job_ID': job_id,
                'Job_Title': job_data.get('title', 'N/A'),
                'Company': job_data.get('company', 'N/A'),
                'Location': job_data.get('location', 'N/A'),
                'Salary': job_data.get('salary', 'Not specified'),
                'Job_Type': job_data.get('job_type', 'Full-time'),
                'Experience_Level': job_data.get('experience_level', 'N/A'),
                'Posted_Date': job_data.get('posted_date', 'N/A'),
                'Application_Date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'Status': job_data.get('status', 'Found'),
                'Match_Score': job_data.get('match_score', 0),
                'Job_URL': job_data.get('job_url', ''),
                'Company_URL': job_data.get('company_url', ''),
                'Description': job_data.get('description', '')[:500],  # Limit length
                'Required_Skills': job_data.get('required_skills', ''),
                'Applied': job_data.get('applied', False),
                'Easy_Apply': job_data.get('easy_apply', False),
                'Platform': job_data.get('platform', 'Unknown'),
                'Notes': job_data.get('notes', '')
            }
            
            # Add to dataframe
            self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)
            
            print(f"✅ Added job: {new_row['Job_Title']} at {new_row['Company']}")
            return job_id
            
        except Exception as e:
            print(f"❌ Error adding job: {e}")
            return None
    
    def update_job_status(self, job_id, status, notes=''):
        """Update job application status"""
        try:
            idx = self.df[self.df['Job_ID'] == job_id].index
            if len(idx) > 0:
                self.df.loc[idx, 'Status'] = status
                if notes:
                    self.df.loc[idx, 'Notes'] = notes
                print(f"✅ Updated job {job_id}: {status}")
            else:
                print(f"⚠️ Job {job_id} not found")
        except Exception as e:
            print(f"❌ Error updating job: {e}")
    
    def mark_as_applied(self, job_id):
        """Mark job as applied"""
        self.update_job_status(job_id, 'Applied')
        try:
            idx = self.df[self.df['Job_ID'] == job_id].index
            if len(idx) > 0:
                self.df.loc[idx, 'Applied'] = True
                self.df.loc[idx, 'Application_Date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        except Exception as e:
            print(f"❌ Error marking as applied: {e}")
    
    def get_jobs_by_status(self, status):
        """Get jobs filtered by status"""
        return self.df[self.df['Status'] == status]
    
    def get_unapplied_jobs(self):
        """Get jobs not yet applied to"""
        return self.df[self.df['Applied'] == False]
    
    def get_statistics(self):
        """Get application statistics"""
        stats = {
            'total_jobs': len(self.df),
            'applied': len(self.df[self.df['Applied'] == True]),
            'pending': len(self.df[self.df['Applied'] == False]),
            'easy_apply': len(self.df[self.df['Easy_Apply'] == True]),
            'platforms': self.df['Platform'].value_counts().to_dict(),
            'locations': self.df['Location'].value_counts().head(5).to_dict(),
            'companies': self.df['Company'].value_counts().head(10).to_dict(),
            'avg_match_score': self.df['Match_Score'].mean() if len(self.df) > 0 else 0
        }
        return stats
    
    def save_to_excel(self):
        """Save data to Excel file"""
        try:
            # Sort by application date (newest first)
            self.df_sorted = self.df.sort_values('Application_Date', ascending=False)
            
            # Save with formatting
            with pd.ExcelWriter(self.excel_file, engine='openpyxl') as writer:
                self.df_sorted.to_excel(writer, index=False, sheet_name='Job Applications')
                
                # Auto-adjust column widths
                worksheet = writer.sheets['Job Applications']
                for idx, col in enumerate(self.df_sorted.columns):
                    max_length = max(
                        self.df_sorted[col].astype(str).map(len).max(),
                        len(col)
                    )
                    worksheet.column_dimensions[chr(65 + idx)].width = min(max_length + 2, 50)
            
            print(f"✅ Saved to Excel: {self.excel_file}")
            return str(self.excel_file)
            
        except Exception as e:
            print(f"❌ Error saving to Excel: {e}")
            return None
    
    def export_to_csv(self):
        """Export data to CSV"""
        try:
            csv_file = self.excel_dir / f"job_applications_{self.current_date}.csv"
            self.df.to_csv(csv_file, index=False, encoding='utf-8')
            print(f"✅ Exported to CSV: {csv_file}")
            return str(csv_file)
        except Exception as e:
            print(f"❌ Error exporting to CSV: {e}")
            return None
    
    def log_activity(self, activity_type, message):
        """Log activity"""
        try:
            log_file = self.logs_dir / f"activity_{self.current_date}.log"
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"[{timestamp}] [{activity_type}] {message}\n")
        
        except Exception as e:
            print(f"⚠️ Logging error: {e}")
    
    def generate_daily_report(self):
        """Generate daily summary report"""
        stats = self.get_statistics()
        
        report = f"""
╔══════════════════════════════════════════════╗
║     DAILY JOB APPLICATION REPORT            ║
║     Date: {self.current_date}                    ║
╚══════════════════════════════════════════════╝

📊 Statistics:
   • Total Jobs Found: {stats['total_jobs']}
   • Applications Sent: {stats['applied']}
   • Pending Applications: {stats['pending']}
   • Easy Apply Available: {stats['easy_apply']}
   • Average Match Score: {stats['avg_match_score']:.1f}%

🌍 Top Locations:
"""
        for loc, count in list(stats['locations'].items())[:5]:
            report += f"   • {loc}: {count}\n"
        
        report += "\n🏢 Top Companies:\n"
        for company, count in list(stats['companies'].items())[:5]:
            report += f"   • {company}: {count}\n"
        
        report += "\n💼 Platforms:\n"
        for platform, count in stats['platforms'].items():
            report += f"   • {platform}: {count}\n"
        
        # Save report
        report_file = self.data_dir / "logs" / f"daily_report_{self.current_date}.txt"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)
        
        print(report)
        print(f"\n✅ Report saved to: {report_file}")
        
        return report


# Test
if __name__ == "__main__":
    manager = JobDataManager()
    
    # Test adding a job
    test_job = {
        'title': 'Python Developer',
        'company': 'Tech Corp',
        'location': 'Remote',
        'salary': '$100k - $120k',
        'job_url': 'https://example.com',
        'platform': 'LinkedIn',
        'easy_apply': True,
        'match_score': 85
    }
    
    job_id = manager.add_job(test_job)
    manager.save_to_excel()
    manager.generate_daily_report()