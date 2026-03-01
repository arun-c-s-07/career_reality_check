"""
Script to clean up duplicate job entries in the database
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_reality_check.settings')
django.setup()

from careers.models import Job, JobMetrics, UserResponse
from django.db.models import Count

def cleanup_duplicates():
    """Find and remove duplicate job entries"""
    
    print("=" * 70)
    print("Cleaning Up Duplicate Jobs")
    print("=" * 70)
    print()
    
    # Find duplicate job names (case-insensitive)
    print("1. Searching for duplicates...")
    
    all_jobs = Job.objects.all()
    job_names = {}
    duplicates = []
    
    for job in all_jobs:
        name_lower = job.name.lower()
        if name_lower in job_names:
            duplicates.append((job_names[name_lower], job))
            print(f"   Found duplicate: '{job_names[name_lower].name}' (ID: {job_names[name_lower].id}) and '{job.name}' (ID: {job.id})")
        else:
            job_names[name_lower] = job
    
    if not duplicates:
        print("   ✓ No duplicates found!")
        print("\n" + "=" * 70)
        return
    
    print(f"\n   Total duplicates found: {len(duplicates)}")
    
    # Clean up duplicates
    print("\n2. Cleaning up duplicates...")
    
    for original, duplicate in duplicates:
        print(f"\n   Processing: '{duplicate.name}' (ID: {duplicate.id})")
        print(f"   Keeping: '{original.name}' (ID: {original.id})")
        
        # Move user responses to original job
        responses = UserResponse.objects.filter(job=duplicate)
        if responses.exists():
            print(f"      Moving {responses.count()} user responses...")
            for response in responses:
                # Check if user already has response for original job
                existing = UserResponse.objects.filter(
                    user=response.user,
                    job=original
                ).first()
                
                if existing:
                    # Keep the newer one
                    if response.created_at > existing.created_at:
                        existing.delete()
                        response.job = original
                        response.save()
                        print(f"         Updated response for {response.user.username}")
                    else:
                        response.delete()
                        print(f"         Kept existing response for {response.user.username}")
                else:
                    response.job = original
                    response.save()
                    print(f"         Moved response for {response.user.username}")
        
        # Check for comparison history references
        from careers.models import ComparisonHistory
        histories = ComparisonHistory.objects.all()
        for history in histories:
            if duplicate.name in history.careers_compared:
                print(f"      Updating comparison history for {history.user.username}")
                history.careers_compared = [
                    original.name if name == duplicate.name else name 
                    for name in history.careers_compared
                ]
                history.save()
        
        # Delete duplicate job metrics first
        try:
            if hasattr(duplicate, 'metrics'):
                duplicate.metrics.delete()
                print(f"      ✓ Deleted duplicate metrics")
        except Exception as e:
            print(f"      Note: {e}")
        
        # Delete duplicate job
        try:
            duplicate.delete()
            print(f"      ✓ Deleted duplicate job: '{duplicate.name}'")
        except Exception as e:
            print(f"      ✗ Error deleting job: {e}")
    
    print("\n3. Verification...")
    remaining_jobs = Job.objects.all()
    print(f"   Total jobs in database: {remaining_jobs.count()}")
    
    # Check for any remaining duplicates
    job_names_check = {}
    remaining_duplicates = False
    for job in remaining_jobs:
        name_lower = job.name.lower()
        if name_lower in job_names_check:
            print(f"   ⚠️ Still duplicate: '{job.name}'")
            remaining_duplicates = True
        else:
            job_names_check[name_lower] = job
    
    if not remaining_duplicates:
        print("   ✓ No duplicates remaining!")
    
    print("\n" + "=" * 70)
    print("Cleanup Complete!")
    print("=" * 70)
    
    print("\nSummary:")
    print(f"  • Duplicates removed: {len(duplicates)}")
    print(f"  • Jobs remaining: {remaining_jobs.count()}")
    print(f"  • Database cleaned: ✓")

if __name__ == "__main__":
    cleanup_duplicates()
