# Career Reality Check - System Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│  (HTML Templates + Bootstrap + Chart.js + JavaScript)       │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      DJANGO FRAMEWORK                        │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   URL Router │→ │    Views     │→ │   Templates  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                           │                                  │
│                           ▼                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Models     │  │   Scraper    │  │  Question    │     │
│  │  (Database)  │  │   Module     │  │  Generator   │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    SQLite DATABASE                           │
│  (Jobs, JobMetrics, UserResponse, ComparisonHistory)        │
└─────────────────────────────────────────────────────────────┘
```

## Application Flow

### 1. User Registration/Login Flow
```
User → Register/Login Form → Django Auth → Session Created → Redirect to Home
```

### 2. Career Search Flow
```
User enters career name
    ↓
Search view checks database
    ↓
Career exists? ──No──→ Scraper Module
    │                      ↓
    │                  Collect data
    │                      ↓
    │                  Analyze text
    │                      ↓
    │                  Calculate metrics
    │                      ↓
    │                  Save to database
    │                      ↓
    Yes ←─────────────────┘
    ↓
Display job details page with charts
```

### 3. Suitability Test Flow
```
User clicks "Take Test"
    ↓
Question Generator reads job metrics
    ↓
Generate 5-6 dynamic questions
    ↓
Display test form
    ↓
User submits answers
    ↓
Calculate fit score
    ↓
Save UserResponse to database
    ↓
Display results with interpretation
```

### 4. Career Comparison Flow
```
User adds careers to comparison list (stored in session)
    ↓
User clicks "Compare Careers"
    ↓
Retrieve jobs from database
    ↓
Calculate recommendations
    ↓
Determine best career
    ↓
Display comparison page with charts
    ↓
Save ComparisonHistory to database
```

## Module Architecture

### Views Module (views.py)
```
┌─────────────────────────────────────┐
│         View Functions              │
├─────────────────────────────────────┤
│ • home()                            │
│ • register()                        │
│ • login_view()                      │
│ • logout_view()                     │
│ • search_career()                   │
│ • job_details()                     │
│ • suitability_test()                │
│ • test_result()                     │
│ • add_to_compare()                  │
│ • remove_from_compare()             │
│ • compare_careers()                 │
│ • clear_compare_list()              │
└─────────────────────────────────────┘
```

### Scraper Module (scraper.py)
```
┌─────────────────────────────────────┐
│    CareerDataScraper Class          │
├─────────────────────────────────────┤
│ Attributes:                         │
│ • career_name                       │
│ • collected_text                    │
│ • STRESS_KEYWORDS                   │
│ • WORK_LIFE_KEYWORDS                │
│ • MENTAL_PRESSURE_KEYWORDS          │
├─────────────────────────────────────┤
│ Methods:                            │
│ • search_career_info()              │
│ • analyze_text()                    │
│ • _calculate_keyword_score()        │
│ • collect_and_analyze()             │
└─────────────────────────────────────┘
```

### Question Generator Module (question_generator.py)
```
┌─────────────────────────────────────┐
│  DynamicQuestionGenerator Class     │
├─────────────────────────────────────┤
│ Attributes:                         │
│ • metrics (JobMetrics object)       │
│ • questions (list)                  │
├─────────────────────────────────────┤
│ Methods:                            │
│ • generate_questions()              │
│   - Check stress_level              │
│   - Check work_life_balance         │
│   - Check mental_pressure           │
│   - Return 5-6 questions            │
│                                     │
│ • calculate_fit_score()             │
│   - Map answers to points           │
│   - Calculate percentage            │
│   - Return fit score                │
└─────────────────────────────────────┘
```

## Database Schema

```
┌─────────────────────┐
│        Job          │
├─────────────────────┤
│ id (PK)             │
│ name (unique)       │
│ created_at          │
│ updated_at          │
└─────────────────────┘
          │
          │ 1:1
          ▼
┌─────────────────────┐
│    JobMetrics       │
├─────────────────────┤
│ id (PK)             │
│ job_id (FK)         │
│ stress_level        │
│ work_life_balance   │
│ mental_pressure     │
│ description         │
└─────────────────────┘

┌─────────────────────┐
│        User         │
│  (Django built-in)  │
├─────────────────────┤
│ id (PK)             │
│ username            │
│ password (hashed)   │
│ email               │
└─────────────────────┘
          │
          │ 1:N
          ▼
┌─────────────────────┐
│   UserResponse      │
├─────────────────────┤
│ id (PK)             │
│ user_id (FK)        │
│ job_id (FK)         │
│ answers (JSON)      │
│ fit_score           │
│ created_at          │
└─────────────────────┘

┌─────────────────────┐
│ ComparisonHistory   │
├─────────────────────┤
│ id (PK)             │
│ user_id (FK)        │
│ careers_compared    │
│ date                │
└─────────────────────┘
```

## Data Processing Pipeline

### Scraping & Analysis Pipeline
```
Career Name Input
    ↓
┌─────────────────────────────────┐
│  1. Search Career Info          │
│     • Generate sample data      │
│     • (In production: scrape)   │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  2. Text Analysis               │
│     • Convert to lowercase      │
│     • Count keywords            │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  3. Score Calculation           │
│     • Base score = 5.0          │
│     • Add positive keywords     │
│     • Subtract negative         │
│     • Clamp to 1-10 range       │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  4. Metrics Output              │
│     • stress_level              │
│     • work_life_balance         │
│     • mental_pressure           │
│     • description               │
└─────────────────────────────────┘
```

### Question Generation Pipeline
```
JobMetrics Input
    ↓
┌─────────────────────────────────┐
│  1. Analyze Stress Level        │
│     if >= 7: 3 questions        │
│     if 4-6: 1 question          │
│     if < 4: 1 question          │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  2. Analyze Work-Life Balance   │
│     if <= 5: 2 questions        │
│     if > 5: 1 question          │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  3. Analyze Mental Pressure     │
│     if >= 7: 3 questions        │
│     if 4-6: 1 question          │
│     if < 4: 1 question          │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  4. Add General Question        │
│     "Are you passionate..."     │
└─────────────────────────────────┘
    ↓
Return first 6 questions
```

### Scoring Pipeline
```
User Answers
    ↓
┌─────────────────────────────────┐
│  1. Map Answers to Points       │
│     Yes = 5                     │
│     Sometimes = 3               │
│     No = 1                      │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  2. Calculate Total             │
│     total_score = sum(points)   │
│     max_score = questions × 5   │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  3. Calculate Percentage        │
│     fit = (total/max) × 100     │
└─────────────────────────────────┘
    ↓
┌─────────────────────────────────┐
│  4. Determine Suitability       │
│     >= 80: Highly Suitable      │
│     >= 50: Moderately Suitable  │
│     < 50: Low Suitability       │
└─────────────────────────────────┘
```

## Component Interaction Diagram

```
┌──────────┐
│  User    │
└────┬─────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│            Browser (Client)                 │
│  • HTML Forms                               │
│  • JavaScript (Chart.js)                    │
│  • Bootstrap CSS                            │
└────┬────────────────────────────────────────┘
     │ HTTP Request
     ▼
┌─────────────────────────────────────────────┐
│         Django URL Router                   │
│  • Maps URLs to views                       │
└────┬────────────────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────┐
│            View Layer                       │
│  • Process request                          │
│  • Call business logic                      │
│  • Prepare context                          │
└────┬────────────────────────────────────────┘
     │
     ├──────────────┬──────────────┬──────────┐
     ▼              ▼              ▼          ▼
┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────┐
│ Models  │  │ Scraper  │  │Question  │  │Auth  │
│         │  │          │  │Generator │  │      │
└────┬────┘  └────┬─────┘  └────┬─────┘  └──┬───┘
     │            │             │            │
     ▼            ▼             ▼            ▼
┌─────────────────────────────────────────────┐
│           Database Layer                    │
│  • SQLite                                   │
│  • ORM queries                              │
└─────────────────────────────────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────────┐
│         Security Layers                     │
├─────────────────────────────────────────────┤
│ 1. CSRF Protection                          │
│    • Token validation on forms              │
├─────────────────────────────────────────────┤
│ 2. Password Security                        │
│    • Hashing (PBKDF2)                       │
│    • Validation rules                       │
├─────────────────────────────────────────────┤
│ 3. SQL Injection Prevention                 │
│    • Django ORM                             │
│    • Parameterized queries                  │
├─────────────────────────────────────────────┤
│ 4. XSS Prevention                           │
│    • Template auto-escaping                 │
│    • Safe string handling                   │
├─────────────────────────────────────────────┤
│ 5. Session Security                         │
│    • Secure cookies                         │
│    • Session expiration                     │
├─────────────────────────────────────────────┤
│ 6. Authentication                           │
│    • Login required decorators              │
│    • Permission checks                      │
└─────────────────────────────────────────────┘
```

## Deployment Architecture (Production)

```
┌─────────────────────────────────────────────┐
│            Load Balancer                    │
└────┬────────────────────────────────────────┘
     │
     ├──────────────┬──────────────┐
     ▼              ▼              ▼
┌──────────┐  ┌──────────┐  ┌──────────┐
│ Web      │  │ Web      │  │ Web      │
│ Server 1 │  │ Server 2 │  │ Server 3 │
│ (Gunicorn│  │ (Gunicorn│  │ (Gunicorn│
└────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │             │
     └─────────────┼─────────────┘
                   ▼
     ┌─────────────────────────┐
     │   Application Server    │
     │   (Django)              │
     └────┬────────────────────┘
          │
          ├──────────┬──────────┐
          ▼          ▼          ▼
     ┌────────┐ ┌────────┐ ┌────────┐
     │Database│ │ Cache  │ │ Static │
     │(Postgre│ │(Redis) │ │ Files  │
     │SQL)    │ │        │ │ (CDN)  │
     └────────┘ └────────┘ └────────┘
```

## Technology Stack Layers

```
┌─────────────────────────────────────────────┐
│         Presentation Layer                  │
│  • HTML5                                    │
│  • CSS3 / Bootstrap 5.3                     │
│  • JavaScript / Chart.js 4.4                │
└─────────────────────────────────────────────┘
                    ↕
┌─────────────────────────────────────────────┐
│         Application Layer                   │
│  • Django 4.2.7                             │
│  • Python 3.8+                              │
│  • Django Templates                         │
└─────────────────────────────────────────────┘
                    ↕
┌─────────────────────────────────────────────┐
│         Business Logic Layer                │
│  • Views (Controllers)                      │
│  • Scraper Module                           │
│  • Question Generator                       │
│  • Scoring System                           │
└─────────────────────────────────────────────┘
                    ↕
┌─────────────────────────────────────────────┐
│         Data Access Layer                   │
│  • Django ORM                               │
│  • Models                                   │
│  • Migrations                               │
└─────────────────────────────────────────────┘
                    ↕
┌─────────────────────────────────────────────┐
│         Database Layer                      │
│  • SQLite (Development)                     │
│  • PostgreSQL (Production)                  │
└─────────────────────────────────────────────┘
```

## File Structure Tree

```
career_reality_check/
│
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── db.sqlite3                     # Database file
├── README.md                      # Project overview
├── SETUP_INSTRUCTIONS.md          # Setup guide
├── FEATURES.md                    # Features documentation
├── QUICK_REFERENCE.md             # Quick reference
├── ARCHITECTURE.md                # This file
├── start_server.bat               # Windows startup script
│
├── career_reality_check/          # Project configuration
│   ├── __init__.py
│   ├── settings.py                # Django settings
│   ├── urls.py                    # Root URL configuration
│   ├── wsgi.py                    # WSGI configuration
│   └── asgi.py                    # ASGI configuration
│
├── careers/                       # Main application
│   ├── __init__.py
│   ├── models.py                  # Database models
│   ├── views.py                   # View functions
│   ├── urls.py                    # App URL routing
│   ├── admin.py                   # Admin configuration
│   ├── apps.py                    # App configuration
│   ├── scraper.py                 # Web scraping module
│   ├── question_generator.py     # Question generation
│   ├── tests.py                   # Unit tests
│   │
│   ├── migrations/                # Database migrations
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   │
│   ├── templates/                 # HTML templates
│   │   └── careers/
│   │       ├── base.html          # Base template
│   │       ├── home.html          # Home page
│   │       ├── register.html      # Registration
│   │       ├── login.html         # Login
│   │       ├── search.html        # Search page
│   │       ├── job_details.html   # Job details
│   │       ├── suitability_test.html  # Test page
│   │       ├── test_result.html   # Results page
│   │       └── compare.html       # Comparison page
│   │
│   └── templatetags/              # Custom template tags
│       ├── __init__.py
│       └── career_filters.py      # Custom filters
│
└── static/                        # Static files
    └── (CSS, JS, images)
```

This architecture provides a clear, modular, and scalable foundation for the Career Reality Check application.
