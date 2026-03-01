"""
Test script for skills scraping from O*NET
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_reality_check.settings')
django.setup()

from careers.scraper import CareerDataScraper

def test_skills_scraping():
    """Test skills scraping with various careers"""
    
    print("=" * 70)
    print("Testing Skills Scraping from O*NET Online")
    print("=" * 70)
    print()
    
    test_careers = [
        "Software Engineer",
        "Nurse",
        "Teacher",
        "Accountant"
    ]
    
    for career in test_careers:
        print(f"\n{'='*70}")
        print(f"Testing: {career}")
        print('='*70)
        
        try:
            scraper = CareerDataScraper(career)
            metrics = scraper.collect_and_analyze()
            
            print(f"\n✓ Successfully analyzed '{career}'")
            print(f"\nMetrics:")
            print(f"  • Stress Level: {metrics['stress_level']}/10")
            print(f"  • Work-Life Balance: {metrics['work_life_balance']}/10")
            print(f"  • Mental Pressure: {metrics['mental_pressure']}/10")
            
            skills = metrics.get('skills', [])
            if skills:
                print(f"\n💼 Required Skills ({len(skills)} found):")
                for i, skill in enumerate(skills, 1):
                    print(f"  {i}. {skill}")
            else:
                print("\n⚠️ No skills found")
            
        except Exception as e:
            print(f"✗ Error analyzing '{career}': {e}")
    
    print("\n" + "=" * 70)
    print("Test Complete!")
    print("=" * 70)

if __name__ == "__main__":
    test_skills_scraping()
