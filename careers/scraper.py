"""
Career Data Scraper Module

DATA SOURCE: O*NET Online (https://www.onetonline.org/)
========================================================

This module scrapes career data from O*NET Online, the official source
for occupational information from the U.S. Department of Labor.

O*NET provides comprehensive career information including:
- Job descriptions
- Work activities and context
- Skills and abilities required
- Work values and interests
- Job outlook and wages

The scraper extracts text from O*NET career pages and analyzes it
using keyword-based scoring to determine stress levels, work-life
balance, and mental pressure.

FALLBACK: If O*NET scraping fails, uses sample data as backup.
"""

import requests
from bs4 import BeautifulSoup
import re
import time

class CareerDataScraper:
    """
    Module to scrape and analyze career data from O*NET Online
    
    DATA SOURCE: https://www.onetonline.org/
    
    O*NET Online is the official source for occupational information
    from the U.S. Department of Labor. It's free, legal, and comprehensive.
    
    The scraper:
    1. Searches O*NET for the career
    2. Extracts job description and work context
    3. Analyzes text using keyword scoring
    4. Calculates stress, work-life balance, and mental pressure metrics
    5. Falls back to sample data if scraping fails
    """
    
    # Keyword dictionaries for scoring
    STRESS_KEYWORDS = {
    'high': [
        'deadline', 'tight deadline', 'time pressure', 'under pressure',
        'pressure', 'fast-paced', 'rapid pace', 'intense',
        'high-pressure', 'burnout', 'exhausting', 'overwhelming',
        'heavy workload', 'high workload', 'overloaded',
        'demanding', 'stressful', 'stress-inducing',
        'urgent', 'crisis', 'emergency', 'escalation',
        'conflict', 'high expectations', 'target-driven',
        'quota', 'performance-driven', 'unpredictable',
        'high volume', 'competing priorities',
        'long hours', 'extended hours', 'overtime'
    ],
    'low': [
        'relaxed', 'calm', 'peaceful', 'low-pressure',
        'steady', 'steady pace', 'predictable',
        'routine', 'structured', 'stable environment',
        'manageable workload', 'consistent schedule',
        'regular hours', 'minimal stress',
        'supportive environment'
    ]
}

    WORK_LIFE_KEYWORDS = {
    'positive': [
        'flexible', 'flexible schedule', 'remote',
        'hybrid', 'work from home', 'balanced',
        'work-life', 'work-life balance',
        'vacation', 'vacation time', 'paid time off',
        'time off', 'family time', 'personal time',
        'weekends off', 'holidays',
        'four-day week', 'compressed schedule',
        'autonomy', 'results-oriented'
    ],
    'negative': [
        'long hours', 'extended hours',
        'overtime', 'mandatory overtime',
        'weekends', 'weekends required',
        'nights', 'night shift',
        'rotating shifts', 'on-call',
        '24/7', 'around the clock',
        'no time', 'always available',
        'after-hours', 'sacrifice',
        'demanding schedule', 'irregular hours',
        'frequent travel'
    ]
}

    MENTAL_PRESSURE_KEYWORDS = {
    'high': [
        'complex', 'highly complex', 'difficult',
        'challenging', 'analytical',
        'concentration', 'focus', 'deep focus',
        'multitask', 'multitasking',
        'multiple priorities',
        'responsibility', 'high responsibility',
        'critical', 'critical thinking',
        'decision', 'decision-making',
        'problem-solving', 'strategic thinking',
        'ambiguity', 'risk assessment',
        'troubleshooting', 'accountable'
    ],
    'low': [
        'simple', 'routine', 'repetitive',
        'straightforward', 'easy',
        'clear instructions',
        'well-defined process',
        'standard procedures',
        'limited decision-making'
    ]
}
    def __init__(self, career_name):
        self.career_name = career_name
        self.collected_text = []
    
    def search_career_info(self):
        """
        Search for career information from O*NET Online
        Falls back to sample data if scraping fails
        Returns dict with 'text' and 'skills' keys
        """
        # Try to scrape from O*NET Online
        onet_data = self._scrape_from_onet()
        
        if onet_data:
            return onet_data
        
        # Fallback to sample data if scraping fails
        print(f"O*NET scraping failed for '{self.career_name}', using sample data")
        return {
            'text': self._generate_sample_data(),
            'skills': self._get_sample_skills()
        }
    
    def _get_sample_skills(self):
        """
        Generate sample skills based on career type
        Used as fallback when O*NET scraping fails
        """
        career_lower = self.career_name.lower()
        
        # Common skills by career type
        if 'software' in career_lower or 'developer' in career_lower or 'programmer' in career_lower:
            return [
                'Programming',
                'Problem Solving',
                'Critical Thinking',
                'Active Learning',
                'Complex Problem Solving',
                'Systems Analysis',
                'Technology Design',
                'Troubleshooting'
            ]
        elif 'doctor' in career_lower or 'physician' in career_lower or 'medical' in career_lower:
            return [
                'Critical Thinking',
                'Active Listening',
                'Judgment and Decision Making',
                'Complex Problem Solving',
                'Reading Comprehension',
                'Science',
                'Social Perceptiveness',
                'Monitoring'
            ]
        elif 'teacher' in career_lower or 'educator' in career_lower:
            return [
                'Instructing',
                'Learning Strategies',
                'Active Listening',
                'Speaking',
                'Social Perceptiveness',
                'Monitoring',
                'Reading Comprehension',
                'Writing'
            ]
        elif 'designer' in career_lower:
            return [
                'Active Listening',
                'Critical Thinking',
                'Complex Problem Solving',
                'Coordination',
                'Judgment and Decision Making',
                'Negotiation',
                'Persuasion',
                'Time Management'
            ]
        elif 'nurse' in career_lower:
            return [
                'Active Listening',
                'Critical Thinking',
                'Monitoring',
                'Social Perceptiveness',
                'Service Orientation',
                'Coordination',
                'Speaking',
                'Time Management'
            ]
        else:
            # Generic skills for any career
            return [
                'Critical Thinking',
                'Active Listening',
                'Reading Comprehension',
                'Speaking',
                'Writing',
                'Time Management',
                'Problem Solving',
                'Coordination'
            ]
    
    def _scrape_from_onet(self):
        """
        Scrape career data from O*NET Online
        Returns dict with combined text and skills list, or None if failed
        """
        try:
            # Step 1: Search for the occupation on O*NET
            search_url = "https://www.onetonline.org/find/quick"
            search_params = {'s': self.career_name}
            
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(search_url, params=search_params, headers=headers, timeout=10)
            
            if response.status_code != 200:
                return None
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Step 2: Find the first matching occupation link
            occupation_link = None
            
            # Look for occupation links in search results
            result_links = soup.find_all('a', href=re.compile(r'/link/summary/'))
            
            if result_links:
                # Get the first result
                occupation_link = result_links[0].get('href')
                if not occupation_link.startswith('http'):
                    occupation_link = 'https://www.onetonline.org' + occupation_link
            else:
                # Try direct link format
                career_code = self._guess_onet_code()
                if career_code:
                    occupation_link = f'https://www.onetonline.org/link/summary/{career_code}'
            
            if not occupation_link:
                return None
            
            # Step 3: Scrape the occupation page
            time.sleep(1)  # Be polite, add delay
            
            occ_response = requests.get(occupation_link, headers=headers, timeout=10)
            
            if occ_response.status_code != 200:
                return None
            
            occ_soup = BeautifulSoup(occ_response.content, 'html.parser')
            
            # Step 4: Extract relevant text sections
            collected_text = []
            skills_list = []
            
            # Extract job description/summary
            description = occ_soup.find('div', class_='description')
            if description:
                collected_text.append(description.get_text(strip=True))
            
            # Extract tasks
            tasks_section = occ_soup.find('div', id='Tasks')
            if tasks_section:
                tasks = tasks_section.find_all('li')
                for task in tasks[:10]:  # Limit to first 10 tasks
                    collected_text.append(task.get_text(strip=True))
            
            # Extract work activities
            activities_section = occ_soup.find('div', id='WorkActivities')
            if activities_section:
                activities = activities_section.find_all('li')
                for activity in activities[:10]:
                    collected_text.append(activity.get_text(strip=True))
            
            # Extract work context
            context_section = occ_soup.find('div', id='WorkContext')
            if context_section:
                contexts = context_section.find_all('li')
                for context in contexts[:10]:
                    collected_text.append(context.get_text(strip=True))
            
            # Extract work styles
            styles_section = occ_soup.find('div', id='WorkStyles')
            if styles_section:
                styles = styles_section.find_all('li')
                for style in styles[:10]:
                    collected_text.append(style.get_text(strip=True))
            
            # NEW: Extract skills
            skills_section = occ_soup.find('div', id='Skills')
            if skills_section:
                skill_items = skills_section.find_all('li')
                for skill_item in skill_items[:15]:  # Get top 15 skills
                    skill_text = skill_item.get_text(strip=True)
                    # Clean up the skill text (remove ratings/numbers)
                    skill_name = re.sub(r'\s*—.*$', '', skill_text)  # Remove everything after —
                    skill_name = re.sub(r'\s*\d+(\.\d+)?$', '', skill_name)  # Remove trailing numbers
                    if skill_name and len(skill_name) > 2:
                        skills_list.append(skill_name.strip())
            
            # If no skills found in Skills section, try Knowledge section
            if not skills_list:
                knowledge_section = occ_soup.find('div', id='Knowledge')
                if knowledge_section:
                    knowledge_items = knowledge_section.find_all('li')
                    for knowledge_item in knowledge_items[:15]:
                        knowledge_text = knowledge_item.get_text(strip=True)
                        knowledge_name = re.sub(r'\s*—.*$', '', knowledge_text)
                        knowledge_name = re.sub(r'\s*\d+(\.\d+)?$', '', knowledge_name)
                        if knowledge_name and len(knowledge_name) > 2:
                            skills_list.append(knowledge_name.strip())
            
            # If we collected any text, return it with skills
            if collected_text:
                combined_text = ' '.join(collected_text)
                print(f"Successfully scraped O*NET data for '{self.career_name}' with {len(skills_list)} skills")
                return {
                    'text': combined_text,
                    'skills': skills_list
                }
            
            return None
            
        except Exception as e:
            print(f"Error scraping O*NET for '{self.career_name}': {e}")
            return None
    
    def _guess_onet_code(self):
        """
        Try to guess O*NET code for common careers
        This is a helper for direct access when search fails
        """
        # Common career to O*NET code mappings
        code_map = {
            'software engineer': '15-1252.00',
            'software developer': '15-1252.00',
            'computer programmer': '15-1251.00',
            'web developer': '15-1254.00',
            'doctor': '29-1216.00',
            'physician': '29-1216.00',
            'nurse': '29-1141.00',
            'teacher': '25-2021.00',
            'elementary teacher': '25-2021.00',
            'high school teacher': '25-2031.00',
            'designer': '27-1024.00',
            'graphic designer': '27-1024.00',
            'accountant': '13-2011.00',
            'lawyer': '23-1011.00',
            'engineer': '17-2199.00',
            'manager': '11-1021.00',
            'sales': '41-3099.00',
            'marketing': '11-2021.00',
        }
        
        career_lower = self.career_name.lower()
        
        # Try exact match first
        if career_lower in code_map:
            return code_map[career_lower]
        
        # Try partial match
        for key, code in code_map.items():
            if key in career_lower or career_lower in key:
                return code
        
        return None
    
    def _scrape_from_websites(self):
        """
        Real web scraping implementation (kept for reference)
        Currently not used - O*NET scraping is preferred
        """
        collected_text = []
        
        # Example websites to scrape (replace with actual URLs)
        urls = [
            f"https://www.example-career-site.com/careers/{self.career_name.replace(' ', '-').lower()}",
            # Add more career websites here
        ]
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        for url in urls:
            try:
                response = requests.get(url, headers=headers, timeout=10)
                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Extract text from paragraphs
                    paragraphs = soup.find_all('p')
                    for p in paragraphs:
                        text = p.get_text().strip()
                        if len(text) > 50:  # Only meaningful paragraphs
                            collected_text.append(text)
                    
            except Exception as e:
                print(f"Error scraping {url}: {e}")
                continue
        
        # If scraping failed, fall back to sample data
        if not collected_text:
            return self._generate_sample_data()
        
        return ' '.join(collected_text)
    
    def _generate_sample_data(self):
        """
        Generate sample career data based on common career profiles
        In production, replace with actual web scraping
        """
        career_profiles = {
            'software engineer': {
                'text': """Software engineers work on developing and maintaining software applications. 
                The job involves tight deadlines and can be stressful during project releases. 
                However, many companies offer flexible working hours and remote work options, 
                providing good work-life balance. The role requires intense concentration and 
                problem-solving skills. Engineers often face pressure to meet deadlines but enjoy 
                creative freedom. Multitasking between projects is common."""
            },
            'doctor': {
                'text': """Doctors work in high-pressure environments with critical responsibilities. 
                Long hours and emergency calls are common, making work-life balance challenging. 
                The job is mentally demanding with constant decision-making affecting patient lives. 
                Stress levels are high due to life-or-death situations. Burnout is a significant 
                concern in the medical profession. However, the work is rewarding and meaningful."""
            },
            'teacher': {
                'text': """Teachers work regular school hours with summers off, providing good work-life balance. 
                The job involves moderate stress during exam periods and grading. Classroom management 
                can be challenging and requires patience. Teachers enjoy predictable schedules and 
                vacation time. The role requires concentration when planning lessons but follows 
                a routine structure. Work is meaningful but can be emotionally demanding."""
            },
            'designer': {
                'text': """Designers work on creative projects with varying deadlines. The job offers 
                flexibility and often allows remote work, supporting work-life balance. Stress increases 
                during client presentations and tight deadlines. The role requires intense focus and 
                creative problem-solving. Multitasking between multiple projects is common. 
                Work can be demanding but offers creative freedom and satisfaction."""
            }
        }
        
        # Try to find matching profile
        career_lower = self.career_name.lower()
        for key, profile in career_profiles.items():
            if key in career_lower or career_lower in key:
                return profile['text']
        
        # Default generic profile
        return f"""The {self.career_name} profession involves various responsibilities and challenges. 
        Work schedules can vary with moderate stress during busy periods. The role requires 
        focus and dedication. Work-life balance depends on the specific workplace and position. 
        Professional demands include meeting deadlines and maintaining quality standards. 
        The career offers opportunities for growth and development."""
    
    def analyze_text(self, text):
        """Analyze text and calculate metric scores"""
        text_lower = text.lower()
        
        # Calculate stress level (1-10 scale)
        stress_score = self._calculate_keyword_score(
            text_lower, 
            self.STRESS_KEYWORDS['high'], 
            self.STRESS_KEYWORDS['low']
        )
        
        # Calculate work-life balance (1-10 scale, higher is better)
        work_life_score = self._calculate_keyword_score(
            text_lower,
            self.WORK_LIFE_KEYWORDS['positive'],
            self.WORK_LIFE_KEYWORDS['negative'],
            inverse=True
        )
        
        # Calculate mental pressure (1-10 scale)
        mental_score = self._calculate_keyword_score(
            text_lower,
            self.MENTAL_PRESSURE_KEYWORDS['high'],
            self.MENTAL_PRESSURE_KEYWORDS['low']
        )
        
        return {
            'stress_level': round(stress_score, 1),
            'work_life_balance': round(work_life_score, 1),
            'mental_pressure': round(mental_score, 1),
            'description': text[:500]  # First 500 chars
        }
    
    def _calculate_keyword_score(self, text, positive_keywords, negative_keywords, inverse=False):
        """Calculate score based on keyword frequency"""
        positive_count = sum(text.count(keyword) for keyword in positive_keywords)
        negative_count = sum(text.count(keyword) for keyword in negative_keywords)
        
        # Base score
        base_score = 5.0
        
        # Adjust score based on keyword counts
        if inverse:
            # For work-life balance: positive keywords increase score
            score = base_score + (positive_count * 0.5) - (negative_count * 0.5)
        else:
            # For stress/pressure: positive keywords increase score
            score = base_score + (positive_count * 0.5) - (negative_count * 0.5)
        
        # Clamp between 1 and 10
        return max(1.0, min(10.0, score))
    
    def collect_and_analyze(self):
        """Main method to collect and analyze career data"""
        data = self.search_career_info()
        
        # Handle both dict (with skills) and string (legacy) formats
        if isinstance(data, dict):
            text = data.get('text', '')
            skills = data.get('skills', [])
        else:
            text = data
            skills = []
        
        metrics = self.analyze_text(text)
        metrics['skills'] = skills  # Add skills to metrics
        return metrics
