import re
from pathlib import Path
import json

class ResumeOptimizer:
    """Free AI-powered resume optimization"""
    
    def __init__(self):
        self.skills_database = self.load_skills_database()
        self.action_verbs = [
            "Developed", "Implemented", "Designed", "Created", "Built",
            "Engineered", "Architected", "Optimized", "Improved", "Enhanced",
            "Automated", "Streamlined", "Integrated", "Collaborated", "Led",
            "Managed", "Coordinated", "Achieved", "Delivered", "Reduced",
            "Increased", "Accelerated", "Transformed", "Pioneered", "Spearheaded"
        ]
    
    def load_skills_database(self):
        """Load common tech skills"""
        return {
            'programming_languages': [
                'Python', 'JavaScript', 'Java', 'C++', 'C#', 'Ruby', 'Go',
                'TypeScript', 'PHP', 'Swift', 'Kotlin', 'Rust', 'Scala'
            ],
            'frameworks': [
                'React', 'Angular', 'Vue.js', 'Django', 'Flask', 'FastAPI',
                'Spring Boot', 'Node.js', 'Express.js', 'Next.js', 'Laravel'
            ],
            'databases': [
                'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Elasticsearch',
                'Oracle', 'SQL Server', 'DynamoDB', 'Cassandra', 'Neo4j'
            ],
            'cloud': [
                'AWS', 'Azure', 'Google Cloud', 'Docker', 'Kubernetes',
                'Jenkins', 'CI/CD', 'Terraform', 'Ansible'
            ],
            'tools': [
                'Git', 'GitHub', 'GitLab', 'Jira', 'Confluence',
                'VS Code', 'IntelliJ', 'Postman', 'Swagger'
            ]
        }
    
    def analyze_job_description(self, job_description):
        """Extract key requirements from job description"""
        text = job_description.lower()
        
        found_skills = {
            'required_skills': [],
            'preferred_skills': [],
            'keywords': [],
            'experience_level': self._extract_experience_level(text),
            'salary_range': self._extract_salary(text)
        }
        
        # Find skills
        for category, skills in self.skills_database.items():
            for skill in skills:
                if skill.lower() in text:
                    if 'required' in text[:text.find(skill.lower())] if skill.lower() in text else False:
                        found_skills['required_skills'].append(skill)
                    else:
                        found_skills['preferred_skills'].append(skill)
        
        # Extract keywords
        keywords = self._extract_keywords(text)
        found_skills['keywords'] = keywords
        
        return found_skills
    
    def _extract_experience_level(self, text):
        """Extract experience level from job description"""
        if any(word in text for word in ['senior', '5+ years', '7+ years', 'lead']):
            return 'Senior'
        elif any(word in text for word in ['mid-level', '3+ years', '2-4 years']):
            return 'Mid-Level'
        elif any(word in text for word in ['junior', 'entry level', '0-2 years', 'graduate']):
            return 'Entry-Level'
        return 'Not specified'
    
    def _extract_salary(self, text):
        """Extract salary range"""
        salary_pattern = r'\$\s*(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)\s*(?:-|to)\s*\$?\s*(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)'
        match = re.search(salary_pattern, text)
        
        if match:
            return f"${match.group(1)} - ${match.group(2)}"
        return "Not specified"
    
    def _extract_keywords(self, text):
        """Extract important keywords"""
        # Common tech keywords
        common_keywords = [
            'agile', 'scrum', 'api', 'rest', 'graphql', 'microservices',
            'devops', 'ci/cd', 'tdd', 'bdd', 'oop', 'solid', 'design patterns',
            'machine learning', 'ai', 'data science', 'big data', 'analytics',
            'full stack', 'frontend', 'backend', 'mobile', 'responsive',
            'security', 'authentication', 'authorization', 'scalability',
            'performance', 'optimization', 'testing', 'debugging'
        ]
        
        found_keywords = [kw for kw in common_keywords if kw in text]
        return found_keywords[:10]  # Top 10
    
    def optimize_resume_for_job(self, resume_text, job_description):
        """Optimize resume based on job description"""
        
        # Analyze job
        job_analysis = self.analyze_job_description(job_description)
        
        # Generate suggestions
        suggestions = {
            'missing_skills': [],
            'keywords_to_add': [],
            'improvements': [],
            'match_score': 0
        }
        
        resume_lower = resume_text.lower()
        
        # Check missing required skills
        for skill in job_analysis['required_skills']:
            if skill.lower() not in resume_lower:
                suggestions['missing_skills'].append(skill)
        
        # Check missing keywords
        for keyword in job_analysis['keywords']:
            if keyword not in resume_lower:
                suggestions['keywords_to_add'].append(keyword)
        
        # Calculate match score
        total_requirements = len(job_analysis['required_skills']) + len(job_analysis['keywords'])
        if total_requirements > 0:
            matched = total_requirements - len(suggestions['missing_skills']) - len(suggestions['keywords_to_add'])
            suggestions['match_score'] = int((matched / total_requirements) * 100)
        
        # Generate improvement suggestions
        suggestions['improvements'] = self._generate_improvements(
            resume_text, job_analysis, suggestions['match_score']
        )
        
        return {
            'job_analysis': job_analysis,
            'suggestions': suggestions,
            'optimized_bullets': self._generate_optimized_bullets(job_analysis)
        }
    
    def _generate_improvements(self, resume_text, job_analysis, match_score):
        """Generate specific improvement suggestions"""
        improvements = []
        
        if match_score < 70:
            improvements.append("⚠️ Low match score. Consider adding more relevant keywords.")
        
        if not any(verb in resume_text for verb in self.action_verbs[:5]):
            improvements.append("💡 Use strong action verbs like: " + ", ".join(self.action_verbs[:5]))
        
        if len(resume_text.split('\n')) < 10:
            improvements.append("📝 Resume seems short. Add more details about your experience.")
        
        if 'github' not in resume_text.lower() and 'portfolio' not in resume_text.lower():
            improvements.append("🔗 Add links to your GitHub, portfolio, or LinkedIn.")
        
        return improvements
    
    def _generate_optimized_bullets(self, job_analysis):
        """Generate optimized bullet points"""
        bullets = []
        
        for skill in job_analysis['required_skills'][:3]:
            verb = self.action_verbs[hash(skill) % len(self.action_verbs)]
            bullets.append(
                f"• {verb} {skill}-based solutions that improved system performance and user experience"
            )
        
        return bullets
    
    def generate_cover_letter_template(self, job_title, company_name, job_analysis):
        """Generate cover letter template"""
        
        skills_text = ", ".join(job_analysis['required_skills'][:3])
        
        template = f"""Dear Hiring Manager,

I am writing to express my strong interest in the {job_title} position at {company_name}. With my expertise in {skills_text}, I am confident I can contribute significantly to your team.

Key Qualifications:
- Proven experience with {job_analysis['required_skills'][0] if job_analysis['required_skills'] else 'relevant technologies'}
- Strong background in {job_analysis['keywords'][0] if job_analysis['keywords'] else 'software development'}
- Track record of delivering high-quality solutions

I am particularly excited about this opportunity because [customize this section based on company research].

I have attached my resume for your review and would welcome the opportunity to discuss how my skills align with your needs.

Best regards,
[Your Name]
"""
        
        return template
    
    def save_analysis(self, analysis, output_path):
        """Save analysis to JSON file"""
        output_file = Path(output_path) / f"job_analysis_{Path(output_path).stem}.json"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(analysis, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Analysis saved to: {output_file}")


# Test function
if __name__ == "__main__":
    optimizer = ResumeOptimizer()
    
    # Example job description
    job_desc = """
    We are looking for a Senior Python Developer with 5+ years of experience.
    Required skills: Python, Django, PostgreSQL, Docker, AWS
    Nice to have: React, Redis, CI/CD
    Salary: $120,000 - $150,000
    """
    
    # Example resume
    resume = """
    Software Developer with 4 years of experience.
    Skills: Python, Flask, MySQL, JavaScript
    """
    
    # Optimize
    result = optimizer.optimize_resume_for_job(resume, job_desc)
    
    print("Match Score:", result['suggestions']['match_score'], "%")
    print("\nMissing Skills:", result['suggestions']['missing_skills'])
    print("\nSuggested Bullets:")
    for bullet in result['optimized_bullets']:
        print(bullet)