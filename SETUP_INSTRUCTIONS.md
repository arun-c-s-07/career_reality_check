# Career Reality Check - Setup Instructions

## Overview
Career Reality Check is a full-stack Django web application that helps users evaluate career suitability through data-driven analysis of stress levels, work-life balance, and mental pressure.

## Features
- User authentication (registration, login, logout)
- Career search and data collection
- Web scraping module for career data analysis
- Dynamic question generation based on job metrics
- Suitability testing with personalized scoring
- Career comparison (up to 3 careers)
- Interactive charts and visualizations using Chart.js
- Responsive Bootstrap UI

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Optional - for admin access)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### 4. Run the Development Server
```bash
python manage.py runserver
```

The application will be available at: http://127.0.0.1:8000/

## Usage Guide

### For Users:
1. **Register/Login**: Create an account or login to access all features
2. **Search Career**: Enter any profession name to view its metrics
3. **View Career Details**: See stress level, work-life balance, and mental pressure scores
4. **Take Suitability Test**: Answer dynamically generated questions to get your fit score
5. **Compare Careers**: Add up to 3 careers to compare side-by-side
6. **View Results**: See detailed analysis with charts and recommendations

### For Administrators:
1. Access admin panel at: http://127.0.0.1:8000/admin/
2. Login with superuser credentials
3. Manage jobs, metrics, user responses, and comparison history

## Project Structure

```
career_reality_check/
├── careers/                      # Main application
│   ├── models.py                # Database models
│   ├── views.py                 # View functions
│   ├── urls.py                  # URL routing
│   ├── admin.py                 # Admin configuration
│   ├── scraper.py               # Web scraping module
│   ├── question_generator.py   # Dynamic question generator
│   ├── templates/               # HTML templates
│   │   └── careers/
│   │       ├── base.html
│   │       ├── home.html
│   │       ├── search.html
│   │       ├── job_details.html
│   │       ├── suitability_test.html
│   │       ├── test_result.html
│   │       └── compare.html
│   └── templatetags/            # Custom template filters
├── career_reality_check/        # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── db.sqlite3                   # SQLite database (created after migration)
```

## Key Components

### 1. Database Models
- **Job**: Stores career information
- **JobMetrics**: Stores analyzed metrics (stress, balance, pressure)
- **UserResponse**: Stores user test responses and fit scores
- **ComparisonHistory**: Tracks career comparisons

### 2. Web Scraping Module (scraper.py)
- Collects career data from web sources
- Analyzes text using keyword-based scoring
- Calculates metrics on 1-10 scale
- Rule-based logic (no machine learning)

### 3. Dynamic Question Generator (question_generator.py)
- Generates 5-6 questions based on job metrics
- Questions adapt to stress level, work-life balance, and mental pressure
- Calculates fit score from user responses

### 4. Scoring System
- User answers: Yes = 5, Sometimes = 3, No = 1
- Fit Score = (Total Score / Maximum Score) × 100
- Suitability levels:
  - 80-100%: Highly Suitable
  - 50-79%: Moderately Suitable
  - Below 50%: Low Suitability

### 5. Career Comparison
- Compare up to 3 careers simultaneously
- Side-by-side metric comparison
- Visual charts (bar and radar)
- Automatic recommendation based on metrics

## Technology Stack
- **Backend**: Django 4.2.7 (Python)
- **Frontend**: HTML5, CSS3, Bootstrap 5.3
- **Database**: SQLite
- **Visualization**: Chart.js 4.4.0
- **Data Collection**: BeautifulSoup4, Requests

## Sample Careers
The system includes sample data for:
- Software Engineer
- Doctor
- Teacher
- Designer

You can search for any career, and the system will generate appropriate metrics.

## Troubleshooting

### Issue: Module not found
**Solution**: Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: Database errors
**Solution**: Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: Collect static files (for production):
```bash
python manage.py collectstatic
```

## Notes
- This is a development version using SQLite
- For production, configure a production-ready database (PostgreSQL, MySQL)
- Update SECRET_KEY and set DEBUG=False in production
- The scraping module uses sample data; extend it for real web scraping
- All code includes comments for easy understanding

## Future Enhancements
- Real-time web scraping from career websites
- More sophisticated text analysis
- User profile customization
- Career recommendations based on user history
- Export comparison reports
- Social sharing features

## Support
For issues or questions, refer to Django documentation:
- https://docs.djangoproject.com/

## License
Educational project - free to use and modify
