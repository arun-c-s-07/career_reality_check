# Career Reality Check - Features Documentation

## Core Features

### 1. User Authentication System
- **Registration**: New users can create accounts with username and password
- **Login**: Secure authentication using Django's built-in auth system
- **Logout**: Users can safely logout
- **Password Security**: Passwords are hashed using Django's password validators
- **Session Management**: User sessions are maintained across pages

### 2. Career Search
- **Search Interface**: Simple search bar for entering career names
- **Popular Careers**: Quick access to pre-defined careers (Software Engineer, Doctor, Teacher, Designer)
- **Dynamic Career Creation**: If a career doesn't exist, system automatically creates it
- **Case-Insensitive Search**: Search works regardless of capitalization

### 3. Data Collection & Analysis Module

#### Web Scraping (scraper.py)
- **CareerDataScraper Class**: Handles data collection and analysis
- **Keyword-Based Analysis**: Uses predefined keyword dictionaries
- **Metric Calculation**: Computes scores on 1-10 scale

#### Keyword Categories:
**Stress Keywords:**
- High: deadline, pressure, burnout, overtime, demanding, intense, stressful, urgent, crisis, emergency
- Low: relaxed, calm, peaceful, steady, routine, predictable

**Work-Life Balance Keywords:**
- Positive: flexible, remote, balanced, work-life, vacation, time off, family time, personal time
- Negative: long hours, overtime, weekends, nights, on-call, no time, sacrifice

**Mental Pressure Keywords:**
- High: complex, difficult, challenging, concentration, focus, multitask, responsibility, critical
- Low: simple, routine, straightforward, easy, repetitive

#### Scoring Algorithm:
```
Base Score = 5.0
Final Score = Base + (positive_keywords × 0.5) - (negative_keywords × 0.5)
Score Range: 1.0 to 10.0
```

### 4. Dynamic Question Generation

#### Question Generator Logic (question_generator.py)
Questions are generated based on job metrics:

**If Stress Level ≥ 7:**
- "Are you comfortable working under tight deadlines?"
- "Can you handle high-pressure situations effectively?"
- "Do you thrive in fast-paced, demanding environments?"

**If Stress Level 4-6:**
- "Can you manage moderate stress levels at work?"

**If Stress Level < 4:**
- "Do you prefer a calm and predictable work environment?"

**If Work-Life Balance ≤ 5:**
- "Are you willing to work long hours when needed?"
- "Can you sacrifice personal time for career demands?"

**If Work-Life Balance > 5:**
- "Do you value flexible working hours and work-life balance?"

**If Mental Pressure ≥ 7:**
- "Are you good at multitasking and handling multiple responsibilities?"
- "Can you maintain focus and concentration for extended periods?"
- "Do you enjoy solving complex problems?"

**If Mental Pressure 4-6:**
- "Can you handle moderate mental challenges at work?"

**If Mental Pressure < 4:**
- "Do you prefer routine and straightforward tasks?"

**Always Included:**
- "Are you passionate about this career field?"

**Total Questions**: 5-6 questions per career

### 5. Suitability Testing System

#### Answer Scoring:
- **Yes** = 5 points
- **Sometimes** = 3 points
- **No** = 1 point

#### Fit Score Calculation:
```
Total Score = Sum of all answer points
Maximum Score = Number of questions × 5
Fit Percentage = (Total Score / Maximum Score) × 100
```

#### Suitability Levels:
- **80-100%**: Highly Suitable (Green badge)
- **50-79%**: Moderately Suitable (Yellow badge)
- **0-49%**: Low Suitability (Red badge)

### 6. Career Comparison Feature

#### Comparison Capabilities:
- **Maximum Careers**: 3 at a time
- **Session-Based**: Comparison list stored in user session
- **Add/Remove**: Users can add or remove careers from comparison
- **Clear List**: Option to clear entire comparison list

#### Comparison Metrics:
- Side-by-side metric display
- Visual charts (bar and radar)
- Automatic recommendations

#### Recommendation Logic:
```python
if stress_level >= 7 and work_life_balance <= 5:
    recommendation = "Demanding Career"
elif stress_level <= 5 and work_life_balance >= 7:
    recommendation = "Lifestyle Friendly Career"
else:
    recommendation = "Balanced Career"
```

#### Best Career Selection:
```python
Score = work_life_balance - stress_level
Best Career = Career with highest score
```

### 7. Visualization & Charts

#### Chart Types:
1. **Bar Charts**: Display individual metrics
2. **Radar Charts**: Show career profiles
3. **Comparison Charts**: Compare multiple careers

#### Chart.js Implementation:
- Responsive design
- Interactive tooltips
- Color-coded metrics:
  - Red: Stress Level
  - Green: Work-Life Balance
  - Yellow: Mental Pressure
  - Blue: Fit Score

### 8. Database Models

#### Job Model:
- `name`: Career name (unique)
- `created_at`: Timestamp
- `updated_at`: Timestamp

#### JobMetrics Model:
- `job`: ForeignKey to Job
- `stress_level`: Float (1-10)
- `work_life_balance`: Float (1-10)
- `mental_pressure`: Float (1-10)
- `description`: Text description

#### UserResponse Model:
- `user`: ForeignKey to User
- `job`: ForeignKey to Job
- `answers`: JSON field (questions and answers)
- `fit_score`: Float (0-100)
- `created_at`: Timestamp
- Unique constraint: (user, job)

#### ComparisonHistory Model:
- `user`: ForeignKey to User
- `careers_compared`: JSON field (list of career names)
- `date`: Timestamp

### 9. User Interface

#### Pages:
1. **Home Page**: Introduction and features overview
2. **Search Page**: Career search interface
3. **Job Details Page**: Metrics, charts, and test button
4. **Suitability Test Page**: Dynamic questionnaire
5. **Test Result Page**: Detailed results with interpretation
6. **Compare Page**: Side-by-side career comparison
7. **Login/Register Pages**: Authentication forms

#### UI Components:
- Bootstrap 5.3 responsive design
- Navigation bar with user status
- Alert messages for user feedback
- Cards for content organization
- Tables for data display
- Forms with validation
- Buttons with clear actions

### 10. Admin Panel

#### Admin Features:
- View and manage all jobs
- Edit job metrics
- View user responses
- Track comparison history
- Search and filter capabilities

#### Admin URLs:
- Access: http://127.0.0.1:8000/admin/
- Requires superuser account

## Technical Implementation

### URL Routing:
```
/                           - Home page
/register/                  - User registration
/login/                     - User login
/logout/                    - User logout
/search/                    - Career search
/job/<job_name>/           - Job details
/test/<job_id>/            - Suitability test
/result/<job_id>/          - Test results
/add-compare/<job_id>/     - Add to comparison
/remove-compare/<job_id>/  - Remove from comparison
/compare/                   - Compare careers
/clear-compare/            - Clear comparison list
/admin/                    - Admin panel
```

### Security Features:
- CSRF protection on all forms
- Password hashing with Django validators
- Login required decorators for protected views
- Session-based authentication
- SQL injection protection (Django ORM)

### Data Flow:
1. User searches career → View checks database
2. If not found → Scraper collects data → Metrics calculated → Saved to database
3. User takes test → Questions generated dynamically → Answers saved
4. Fit score calculated → Results displayed with charts
5. User compares careers → Session stores IDs → Comparison page displays data

## Future Enhancement Ideas

1. **Real Web Scraping**: Integrate with actual career websites
2. **Advanced Analytics**: More sophisticated text analysis
3. **User Profiles**: Save preferences and history
4. **Career Recommendations**: AI-based suggestions
5. **Export Reports**: PDF generation of results
6. **Social Features**: Share results, reviews
7. **Mobile App**: Native mobile applications
8. **API**: RESTful API for third-party integration
9. **Multi-language**: Internationalization support
10. **Email Notifications**: Test reminders, new careers

## Performance Considerations

- **Database Indexing**: Unique constraints on job names
- **Session Management**: Lightweight comparison list storage
- **Query Optimization**: Prefetch related metrics
- **Caching**: Can implement Django caching for frequently accessed careers
- **Static Files**: CDN for Bootstrap and Chart.js

## Testing Recommendations

1. **Unit Tests**: Test scraper, question generator, scoring logic
2. **Integration Tests**: Test view functions and database operations
3. **UI Tests**: Test form submissions and navigation
4. **Load Tests**: Test with multiple concurrent users
5. **Security Tests**: Test authentication and authorization

## Maintenance

- Regular database backups
- Monitor scraper performance
- Update keyword dictionaries
- Review and update career profiles
- User feedback integration
