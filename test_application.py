"""
Test script to verify Career Reality Check application setup
Run this after installation to check if everything is working correctly
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_reality_check.settings')
django.setup()

from careers.models import Job, JobMetrics, UserResponse
from careers.scraper import CareerDataScraper
from careers.question_generator import DynamicQuestionGenerator
from django.contrib.auth.models import User

def test_database_connection():
    """Test database connectivity"""
    print("Testing database connection...")
    try:
        count = Job.objects.count()
        print(f"✓ Database connected. Found {count} jobs.")
        return True
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False

def test_scraper_module():
    """Test web scraper functionality"""
    print("\nTesting scraper module...")
    try:
        scraper = CareerDataScraper("Software Engineer")
        metrics = scraper.collect_and_analyze()
        
        assert 'stress_level' in metrics
        assert 'work_life_balance' in metrics
        assert 'mental_pressure' in metrics
        assert 1 <= metrics['stress_level'] <= 10
        assert 1 <= metrics['work_life_balance'] <= 10
        assert 1 <= metrics['mental_pressure'] <= 10
        
        print(f"✓ Scraper working. Sample metrics:")
        print(f"  - Stress Level: {metrics['stress_level']}")
        print(f"  - Work-Life Balance: {metrics['work_life_balance']}")
        print(f"  - Mental Pressure: {metrics['mental_pressure']}")
        return True
    except Exception as e:
        print(f"✗ Scraper error: {e}")
        return False

def test_question_generator():
    """Test dynamic question generation"""
    print("\nTesting question generator...")
    try:
        # Create a test job with metrics
        job, created = Job.objects.get_or_create(name="Test Career")
        metrics, created = JobMetrics.objects.get_or_create(
            job=job,
            defaults={
                'stress_level': 7.5,
                'work_life_balance': 6.0,
                'mental_pressure': 8.0,
                'description': 'Test career description'
            }
        )
        
        generator = DynamicQuestionGenerator(metrics)
        questions = generator.generate_questions()
        
        assert len(questions) >= 5
        assert len(questions) <= 6
        
        print(f"✓ Question generator working. Generated {len(questions)} questions:")
        for i, q in enumerate(questions[:3], 1):
            print(f"  {i}. {q}")
        
        # Test scoring
        test_answers = {q: 'yes' for q in questions}
        fit_score = generator.calculate_fit_score(test_answers)
        assert 0 <= fit_score <= 100
        print(f"✓ Scoring system working. Test score: {fit_score}%")
        
        return True
    except Exception as e:
        print(f"✗ Question generator error: {e}")
        return False

def test_models():
    """Test database models"""
    print("\nTesting database models...")
    try:
        # Test Job model
        job, created = Job.objects.get_or_create(name="Test Job")
        print(f"✓ Job model working. Job: {job.name}")
        
        # Test JobMetrics model
        metrics, created = JobMetrics.objects.get_or_create(
            job=job,
            defaults={
                'stress_level': 5.0,
                'work_life_balance': 7.0,
                'mental_pressure': 6.0,
                'description': 'Test description'
            }
        )
        print(f"✓ JobMetrics model working. Stress: {metrics.stress_level}")
        
        return True
    except Exception as e:
        print(f"✗ Model error: {e}")
        return False

def test_imports():
    """Test all required imports"""
    print("\nTesting imports...")
    try:
        import django
        import requests
        import bs4
        print(f"✓ Django version: {django.get_version()}")
        print(f"✓ All required packages imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print("=" * 60)
    print("Career Reality Check - Application Test Suite")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_database_connection,
        test_models,
        test_scraper_module,
        test_question_generator
    ]
    
    results = []
    for test in tests:
        try:
            result = test()
            results.append(result)
        except Exception as e:
            print(f"✗ Test failed with exception: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print(f"Test Results: {sum(results)}/{len(results)} passed")
    print("=" * 60)
    
    if all(results):
        print("\n✓ All tests passed! Application is ready to use.")
        print("\nNext steps:")
        print("1. Run: python manage.py runserver")
        print("2. Open: http://127.0.0.1:8000/")
        print("3. Register an account and start exploring careers!")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        print("Make sure you have run:")
        print("1. pip install -r requirements.txt")
        print("2. python manage.py migrate")
    
    return all(results)

if __name__ == "__main__":
    try:
        success = run_all_tests()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        sys.exit(1)
