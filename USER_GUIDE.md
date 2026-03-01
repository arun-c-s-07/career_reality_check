# Career Reality Check - User Guide

## Welcome! 👋

This guide will help you get the most out of Career Reality Check, your data-driven career awareness platform.

## Getting Started

### Step 1: Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Set up database
python manage.py migrate

# Start the server
python manage.py runserver
```

### Step 2: Open Your Browser
Navigate to: **http://127.0.0.1:8000/**

## User Journey

### 1. Create Your Account 📝

**Why?** You need an account to take tests and compare careers.

**How?**
1. Click "Register" in the navigation menu
2. Choose a username
3. Create a secure password
4. Confirm your password
5. Click "Register"

**Tips:**
- Use a memorable username
- Password must be at least 8 characters
- You'll be automatically logged in after registration

### 2. Search for a Career 🔍

**How?**
1. Click "Search Career" in the menu
2. Type any profession name (e.g., "Software Engineer", "Doctor", "Teacher")
3. Click "Search" or press Enter

**Or use quick links:**
- Software Engineer
- Doctor
- Teacher
- Designer

**What happens?**
- If the career exists, you'll see its details immediately
- If it's new, the system will analyze it and create a profile (takes 1-2 seconds)

### 3. Understand Career Metrics 📊

When you view a career, you'll see three key metrics:

#### Stress Level (1-10)
- **1-3**: Low stress, calm environment
- **4-6**: Moderate stress, manageable pressure
- **7-10**: High stress, demanding situations

#### Work-Life Balance (1-10)
- **1-3**: Poor balance, long hours
- **4-6**: Moderate balance, some flexibility
- **7-10**: Excellent balance, flexible schedule

#### Mental Pressure (1-10)
- **1-3**: Simple, routine tasks
- **4-6**: Moderate complexity
- **7-10**: High complexity, intense focus required

**Visual Aids:**
- Bar Chart: Compare all three metrics
- Radar Chart: See the career profile at a glance

### 4. Take the Suitability Test ✅

**Why?** Find out if this career matches YOUR preferences and capabilities.

**How?**
1. Click "Take Suitability Test" button
2. Answer 5-6 questions honestly
3. Choose from:
   - **Yes** (5 points) - Definitely describes you
   - **Sometimes** (3 points) - Partially describes you
   - **No** (1 point) - Doesn't describe you
4. Click "Submit Test"

**Question Types:**

If the career is **high stress**, you'll be asked:
- "Are you comfortable working under tight deadlines?"
- "Can you handle high-pressure situations effectively?"

If the career has **low work-life balance**, you'll be asked:
- "Are you willing to work long hours when needed?"
- "Can you sacrifice personal time for career demands?"

If the career requires **high mental focus**, you'll be asked:
- "Are you good at multitasking?"
- "Can you maintain focus for extended periods?"

**Tips:**
- Be honest - this helps you make better decisions
- Think about your actual preferences, not what sounds good
- Consider your past experiences

### 5. Understand Your Results 🎯

After submitting, you'll see:

#### Your Fit Score (0-100%)
- **80-100%**: 🟢 Highly Suitable
  - You're a great match for this career
  - Your preferences align well with job demands
  - Consider pursuing this path
  
- **50-79%**: 🟡 Moderately Suitable
  - This career could work for you
  - Some aspects may require adjustment
  - Review the metrics carefully
  
- **0-49%**: 🔴 Low Suitability
  - This career may not be a good fit
  - Significant challenges expected
  - Consider other options

#### Results Page Shows:
- Career description
- All three metrics
- Your fit percentage
- Detailed interpretation
- Visual chart comparing your score to metrics

**Actions You Can Take:**
- View career details again
- Retake the test
- Search for another career
- Add to comparison list

### 6. Compare Multiple Careers 🔄

**Why?** Make informed decisions by comparing options side-by-side.

**How to Add Careers:**
1. View any career details page
2. Click "Add to Compare" button
3. Repeat for up to 3 careers
4. Click "Compare Careers" in the menu

**Comparison Page Shows:**

For each career:
- Name and description
- All three metrics
- Recommendation badge:
  - 🔴 **Demanding Career**: High stress + Low balance
  - 🟡 **Balanced Career**: Moderate metrics
  - 🟢 **Lifestyle Friendly**: Low stress + High balance
- ⭐ **Best Match** indicator

**Visual Comparisons:**
- Bar Chart: See all metrics side-by-side
- Radar Chart: Compare career profiles
- Color-coded for easy reading

**Best Career Selection:**
The system automatically identifies the best career based on:
- Highest work-life balance
- Lowest stress level
- Overall score calculation

**Managing Your List:**
- Remove individual careers
- Clear entire list
- Add more careers (max 3)

### 7. Make Your Decision 💡

Use the information to:
1. Understand real-world job conditions
2. Assess your personal fit
3. Compare multiple options
4. Make an informed career choice

## Features Explained

### Dynamic Questions
Questions are NOT pre-written. They're generated based on each career's specific metrics, making every test unique and relevant.

### Data-Driven Metrics
Scores are calculated by analyzing career-related text for keywords like:
- Stress: "deadline", "pressure", "burnout"
- Balance: "flexible", "remote", "vacation"
- Pressure: "complex", "multitask", "focus"

### Session-Based Comparison
Your comparison list is saved in your session, so you can browse different careers and come back to compare them.

### Secure Authentication
Your password is hashed and never stored in plain text. Django's built-in security protects your account.

## Tips for Best Results

### When Searching:
- Try different variations (e.g., "Software Developer" vs "Software Engineer")
- Search for specific roles, not general fields
- Use common job titles

### When Taking Tests:
- Answer honestly, not aspirationally
- Think about your actual work style
- Consider your stress tolerance
- Reflect on past experiences

### When Comparing:
- Compare careers in the same field for better insights
- Or compare completely different paths to explore options
- Look at the overall pattern, not just one metric
- Consider the "Best Match" recommendation

### When Interpreting Results:
- A low fit score doesn't mean you CAN'T do the job
- It means you may face more challenges
- High stress isn't always bad if you thrive under pressure
- Work-life balance matters differently to everyone

## Common Questions

### Q: Can I retake a test?
**A:** Yes! Just go to the career page and click "Retake Test". Your new score will replace the old one.

### Q: How many careers can I compare?
**A:** Up to 3 at a time. This keeps the comparison clear and manageable.

### Q: Are the metrics accurate?
**A:** Metrics are based on keyword analysis of career descriptions. They provide general insights but may not reflect every specific job or company.

### Q: Can I see my test history?
**A:** Your most recent test result for each career is saved. You can view it anytime from the career details page.

### Q: What if my career isn't found?
**A:** The system will automatically create a profile for any career you search. It analyzes available data to generate metrics.

### Q: Can I delete my account?
**A:** Contact the administrator or use the Django admin panel if you have access.

## Keyboard Shortcuts

- **Enter** in search box: Submit search
- **Tab**: Navigate between form fields
- **Escape**: Close alerts (if implemented)

## Mobile Usage

The application is fully responsive:
- Works on phones and tablets
- Touch-friendly buttons
- Readable charts
- Collapsible navigation menu

## Privacy & Data

### What We Store:
- Your username and hashed password
- Your test responses and scores
- Careers you've compared
- Timestamps of activities

### What We DON'T Store:
- Personal information (unless you provide it)
- Browsing history outside the app
- Plain text passwords

### Your Data:
- Only you can see your test results
- Admins can see aggregate data
- No data is shared with third parties

## Troubleshooting

### Problem: Can't login
- Check username and password spelling
- Passwords are case-sensitive
- Try registering a new account

### Problem: Career not loading
- Check your internet connection
- Refresh the page
- Try searching again

### Problem: Charts not showing
- Enable JavaScript in your browser
- Try a different browser
- Clear browser cache

### Problem: Test won't submit
- Make sure you answered all questions
- Check for error messages
- Try refreshing and retaking

## Best Practices

### For Students:
- Research multiple careers in your field of interest
- Take tests for careers you're considering
- Compare similar roles to find the best fit
- Use results to guide your education choices

### For Career Changers:
- Compare your current career to potential new ones
- Look for careers with better work-life balance
- Consider stress levels carefully
- Use fit scores to prioritize options

### For Professionals:
- Validate your career choice
- Explore advancement opportunities
- Compare related roles
- Share with mentees or colleagues

## Getting Help

### Documentation:
- **README.md**: Quick overview
- **SETUP_INSTRUCTIONS.md**: Installation help
- **FEATURES.md**: Detailed feature list
- **QUICK_REFERENCE.md**: Command reference
- **ARCHITECTURE.md**: Technical details

### Support:
- Check documentation first
- Review error messages carefully
- Try the test script: `python test_application.py`
- Consult Django documentation for technical issues

## Advanced Usage

### For Developers:
- Access admin panel: http://127.0.0.1:8000/admin/
- Create superuser: `python manage.py createsuperuser`
- View database: Use Django shell or admin panel
- Customize metrics: Edit `scraper.py`
- Add careers manually: Use admin panel or shell

### For Researchers:
- Export comparison data from admin panel
- Analyze user response patterns
- Study career metric distributions
- Track popular career searches

## Conclusion

Career Reality Check helps you make informed career decisions by:
- ✅ Providing data-driven insights
- ✅ Testing your personal fit
- ✅ Comparing multiple options
- ✅ Visualizing complex information

**Remember:** This tool provides guidance, not guarantees. Your success depends on many factors including skills, education, experience, and personal circumstances.

**Good luck with your career journey!** 🚀

---

Need more help? Check the other documentation files or run the test script to verify your installation.
