# Career Reality Check

A Data-Driven Career Awareness Platform built with Django

## Description

Career Reality Check helps users evaluate whether a career suits them by analyzing real-world job conditions including stress levels, work-life balance, and mental pressure. The platform uses web data analysis and personalized suitability testing to provide data-driven career insights.

## Features

✅ User authentication with secure password hashing  
✅ Career search with automatic data collection  
✅ Web scraping and text analysis module  
✅ Dynamic question generation based on job metrics  
✅ Personalized suitability testing  
✅ Career comparison (up to 3 careers)  
✅ Interactive charts and visualizations  
✅ Responsive Bootstrap UI  

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py migrate
```

3. Start the server:
```bash
python manage.py runserver
```

4. Open your browser to: http://127.0.0.1:8000/

## Technology Stack

- **Backend**: Django 4.2.7
- **Frontend**: HTML, CSS, Bootstrap 5.3, JavaScript
- **Database**: SQLite
- **Visualization**: Chart.js 4.4.0
- **Data Collection**: BeautifulSoup4, Requests

## Project Structure

- `careers/` - Main Django application
  - `models.py` - Database models (Job, JobMetrics, UserResponse, ComparisonHistory)
  - `views.py` - View functions for all pages
  - `scraper.py` - Web scraping and data analysis module
  - `question_generator.py` - Dynamic question generation logic
  - `templates/` - HTML templates
- `career_reality_check/` - Django project settings
- `requirements.txt` - Python dependencies
- `SETUP_INSTRUCTIONS.md` - Detailed setup guide

## How It Works

1. **Search**: User searches for a career
2. **Data Collection**: System scrapes and analyzes career data
3. **Metrics Calculation**: Rule-based scoring for stress, work-life balance, and mental pressure
4. **Dynamic Questions**: System generates 5-6 questions based on metrics
5. **Suitability Test**: User answers questions (Yes/Sometimes/No)
6. **Fit Score**: System calculates percentage match (0-100%)
7. **Results**: User sees detailed analysis with charts
8. **Comparison**: User can compare multiple careers side-by-side

## Scoring System

- **Stress Level**: 1-10 scale (higher = more stressful)
- **Work-Life Balance**: 1-10 scale (higher = better balance)
- **Mental Pressure**: 1-10 scale (higher = more demanding)
- **Fit Score**: 0-100% based on user responses
  - 80-100%: Highly Suitable
  - 50-79%: Moderately Suitable
  - Below 50%: Low Suitability

## Documentation

See `SETUP_INSTRUCTIONS.md` for detailed setup and usage instructions.

## Notes

- This is a development version using SQLite
- No machine learning - uses rule-based logic only
- Modular Django structure with clear separation of concerns
- All code includes comments for easy understanding

## License

Educational project - free to use and modify
