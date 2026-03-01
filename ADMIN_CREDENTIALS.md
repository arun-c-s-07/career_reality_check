# Admin Login Credentials

## Admin Panel Access

**URL**: http://127.0.0.1:8000/admin/

## Credentials

**Username**: `admin`  
**Email**: `admin@example.com`  
**Password**: `[The password you just entered]`

---

## What You Can Do in Admin Panel

### View and Manage:
- ✅ All jobs/careers in the database
- ✅ Job metrics (stress, balance, pressure)
- ✅ User accounts
- ✅ User test responses and fit scores
- ✅ Career comparison history

### Actions:
- Add new careers manually
- Edit career metrics
- View user statistics
- Delete old data
- Search and filter records

---

## How to Login

1. **Start the server** (if not running):
   ```bash
   python manage.py runserver
   ```

2. **Open admin panel**:
   ```
   http://127.0.0.1:8000/admin/
   ```

3. **Enter credentials**:
   - Username: `admin`
   - Password: [your password]

4. **Click "Log in"**

---

## Admin Panel Features

### Jobs
- View all careers in database
- See when they were created/updated
- Search by career name
- Add new careers manually

### Job Metrics
- View all career metrics
- Filter by stress level, balance, pressure
- Edit metrics if needed
- See which job each metric belongs to

### User Responses
- See all suitability test results
- View user fit scores
- Filter by score or date
- Search by username or career

### Comparison History
- Track which careers users compared
- See comparison dates
- View user activity

### Users
- Manage user accounts
- View user details
- Change permissions
- Reset passwords

---

## Forgot Password?

If you forget the admin password, create a new superuser:

```bash
python manage.py createsuperuser
```

Or change the password for existing admin:

```bash
python manage.py changepassword admin
```

---

## Create Additional Admin Users

```bash
python manage.py createsuperuser
```

Follow the prompts to create another admin account.

---

## Security Notes

### For Development:
- ✅ Current setup is fine
- ✅ Admin panel is only accessible locally

### For Production:
- ⚠️ Change the username from 'admin' to something unique
- ⚠️ Use a strong, unique password
- ⚠️ Enable HTTPS
- ⚠️ Restrict admin panel access by IP
- ⚠️ Enable two-factor authentication
- ⚠️ Regular security audits

---

## Quick Reference

| Item | Value |
|------|-------|
| **Admin URL** | http://127.0.0.1:8000/admin/ |
| **Username** | admin |
| **Email** | admin@example.com |
| **Password** | [Your password] |

---

## Troubleshooting

### Can't Login?
- Check username and password spelling
- Passwords are case-sensitive
- Make sure server is running
- Try creating a new superuser

### Forgot Password?
```bash
python manage.py changepassword admin
```

### Want to Change Email?
Use Django shell:
```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
user = User.objects.get(username='admin')
user.email = 'newemail@example.com'
user.save()
```

---

## Admin Panel Screenshots (What to Expect)

### Login Page
- Username field
- Password field
- "Log in" button

### Dashboard
- Site administration header
- Links to:
  - Authentication and Authorization
  - Careers (Jobs, Job Metrics, User Responses, Comparison History)

### Jobs Section
- List of all careers
- Search bar
- Add job button
- Edit/Delete options

### Job Metrics Section
- List of all metrics
- Filter by stress/balance/pressure
- Edit metrics
- View related job

---

## Tips

### View Recent Activity
- Check "User responses" to see recent tests
- Check "Comparison history" to see recent comparisons

### Manually Add a Career
1. Go to Jobs → Add job
2. Enter career name
3. Save
4. Go to Job Metrics → Add job metrics
5. Select the job
6. Enter metrics (1-10 scale)
7. Add description
8. Save

### Export Data
- Use Django admin's export features
- Or use Django shell to export to CSV/JSON

---

**Your admin account is ready to use!** 🎉

Just go to http://127.0.0.1:8000/admin/ and login with:
- Username: `admin`
- Password: [your password]
