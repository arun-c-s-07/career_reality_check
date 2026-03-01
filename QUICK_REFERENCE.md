# Career Reality Check - Quick Reference Guide

## Installation (One-Time Setup)

```bash
# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create admin user (optional)
python manage.py createsuperuser
```

## Running the Application

### Option 1: Using the batch file (Windows)
```bash
start_server.bat
```

### Option 2: Manual start
```bash
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

## Common Commands

```bash
# Create superuser for admin access
python manage.py createsuperuser

# Make new migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Check for issues
python manage.py check

# Open Python shell with Django context
python manage.py shell

# Collect static files (for production)
python manage.py collectstatic
```

## Project Files Overview

| File/Folder | Purpose |
|-------------|---------|
| `manage.py` | Django management script |
| `requirements.txt` | Python dependencies |
| `db.sqlite3` | SQLite database (created after migration) |
| `career_reality_check/` | Project settings and configuration |
| `careers/` | Main application code |
| `careers/models.py` | Database models |
| `careers/views.py` | View functions (controllers) |
| `careers/urls.py` | URL routing |
| `careers/scraper.py` | Web scraping module |
| `careers/question_generator.py` | Dynamic question logic |
| `careers/templates/` | HTML templates |
| `careers/admin.py` | Admin panel configuration |
| `static/` | Static files (CSS, JS, images) |

## Key URLs

| URL | Description | Login Required |
|-----|-------------|----------------|
| `/` | Home page | No |
| `/register/` | User registration | No |
| `/login/` | User login | No |
| `/logout/` | User logout | Yes |
| `/search/` | Search careers | No |
| `/job/<name>/` | Career details | No |
| `/test/<id>/` | Suitability test | Yes |
| `/result/<id>/` | Test results | Yes |
| `/compare/` | Compare careers | Yes |
| `/admin/` | Admin panel | Superuser |

## Database Models

### Job
- Stores career names and timestamps

### JobMetrics
- Stores stress_level, work_life_balance, mental_pressure (1-10 scale)
- Linked to Job (one-to-one)

### UserResponse
- Stores user test answers and fit_score
- Linked to User and Job

### ComparisonHistory
- Tracks which careers users compared
- Linked to User

## Scoring System Quick Reference

### Answer Values
- Yes = 5 points
- Sometimes = 3 points
- No = 1 point

### Fit Score Formula
```
Fit Score (%) = (Total Points / Max Points) × 100
```

### Suitability Levels
- 80-100% = Highly Suitable ✅
- 50-79% = Moderately Suitable ⚠️
- 0-49% = Low Suitability ❌

## Troubleshooting

### Problem: "No module named 'django'"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Problem: "Table doesn't exist"
**Solution**: Run migrations
```bash
python manage.py migrate
```

### Problem: "Port already in use"
**Solution**: Use different port
```bash
python manage.py runserver 8080
```

### Problem: Static files not loading
**Solution**: Check STATICFILES_DIRS in settings.py and ensure static folder exists

### Problem: Can't login to admin
**Solution**: Create superuser
```bash
python manage.py createsuperuser
```

## Development Tips

### Adding a New Career Manually (Django Shell)
```python
python manage.py shell

from careers.models import Job, JobMetrics

# Create job
job = Job.objects.create(name="Data Scientist")

# Create metrics
JobMetrics.objects.create(
    job=job,
    stress_level=6.5,
    work_life_balance=7.0,
    mental_pressure=7.5,
    description="Data scientists analyze complex data..."
)
```

### Viewing All Jobs
```python
from careers.models import Job
jobs = Job.objects.all()
for job in jobs:
    print(f"{job.name}: Stress={job.metrics.stress_level}")
```

### Clearing All Data
```bash
# Delete database
del db.sqlite3

# Recreate
python manage.py migrate
```

## Testing the Application

### Test User Flow:
1. Register new account
2. Search for "Software Engineer"
3. View career details and charts
4. Take suitability test
5. View results
6. Add to comparison
7. Search for "Doctor"
8. Add to comparison
9. Go to Compare Careers page
10. View side-by-side comparison

### Test Admin Flow:
1. Create superuser
2. Login to /admin/
3. View jobs and metrics
4. Check user responses
5. Review comparison history

## Production Deployment Checklist

- [ ] Change SECRET_KEY in settings.py
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Use production database (PostgreSQL/MySQL)
- [ ] Set up static file serving
- [ ] Configure HTTPS
- [ ] Set up proper logging
- [ ] Enable CSRF protection
- [ ] Configure email backend
- [ ] Set up backup system
- [ ] Monitor performance
- [ ] Implement rate limiting

## File Sizes (Approximate)

- Total project: ~50 KB (excluding database)
- Database (empty): ~100 KB
- Database (with data): Varies based on usage

## Browser Compatibility

- Chrome: ✅ Fully supported
- Firefox: ✅ Fully supported
- Safari: ✅ Fully supported
- Edge: ✅ Fully supported
- IE11: ⚠️ Limited support (Bootstrap 5 requirement)

## Dependencies

- Django 4.2.7 - Web framework
- beautifulsoup4 4.12.2 - HTML parsing
- requests 2.31.0 - HTTP library

## Support Resources

- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Chart.js Documentation: https://www.chartjs.org/docs/

## License

Educational project - Free to use and modify

---

**Quick Start**: Run `start_server.bat` (Windows) or `python manage.py runserver` and open http://127.0.0.1:8000/
