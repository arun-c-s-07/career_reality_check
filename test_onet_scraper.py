"""
Test script for O*NET scraper
Run this to verify O*NET scraping is working
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_reality_check.settings')
django.setup()

from careers.scraper import CareerDataScraper

def test_onet_scraping():
    """Test O*NET scraping with various careers"""
    
    print("=" * 60)
    print("Testing O*NET Online Scraper")
    print("=" * 60)
    print()
    
    test_careers = [
        "Software Engineer",
        "Doctor",
        "Teacher",
        "Nurse",
        "Accountant"
    ]
    
    for career in test_careers:
        print(f"\nTesting: {career}")
        print("-" * 60)
        
        try:
            scraper = CareerDataScraper(career)
            metrics = scraper.collect_and_analyze()
            
            print(f"✓ Successfully analyzed '{career}'")
            print(f"  Stress Level: {metrics['stress_level']}/10")
            print(f"  Work-Life Balance: {metrics['work_life_balance']}/10")
            print(f"  Mental Pressure: {metrics['mental_pressure']}/10")
            print(f"  Description: {metrics['description'][:100]}...")
            
        except Exception as e:
            print(f"✗ Error analyzing '{career}': {e}")
    
    print("\n" + "=" * 60)
    print("Test Complete!")
    print("=" * 60)

if __name__ == "__main__":
    test_onet_scraping()
