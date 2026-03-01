# Web Scraping Implementation Guide

## Current Status

The application currently uses **sample data** instead of real web scraping. This is intentional for:
- Reliability
- No external dependencies
- Legal compliance
- Fast performance
- Offline functionality

## How to Enable Real Web Scraping

### Option 1: Scrape Career Information Websites

#### Recommended Websites to Scrape:
1. **Indeed Career Guide** - https://www.indeed.com/career-advice/
2. **Bureau of Labor Statistics** - https://www.bls.gov/ooh/
3. **Glassdoor Career Guides** - https://www.glassdoor.com/blog/
4. **The Balance Careers** - https://www.thebalancemoney.com/
5. **CareerOneStop** - https://www.careeronestop.org/

#### Implementation Steps:

1. **Update the scraper.py file**:

```python
def _scrape_from_websites(self):
    """Scrape real career data from websites"""
    collected_text = []
    
    # Example: Scrape from Bureau of Labor Statistics
    career_slug = self.career_name.lower().replace(' ', '-')
    urls = [
        f"https://www.bls.gov/ooh/{career_slug}.htm",
        # Add more URLs
    ]
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    for url in urls:
        try:
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Extract relevant sections
                # Adjust selectors based on website structure
                content_divs = soup.find_all('div', class_='content')
                for div in content_divs:
                    paragraphs = div.find_all('p')
                    for p in paragraphs:
                        text = p.get_text().strip()
                        if len(text) > 50:
                            collected_text.append(text)
                            
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            continue
    
    if collected_text:
        return ' '.join(collected_text)
    else:
        return self._generate_sample_data()  # Fallback
```

2. **Enable real scraping in search_career_info()**:

```python
def search_career_info(self):
    # Comment out sample data
    # return self._generate_sample_data()
    
    # Enable real scraping
    return self._scrape_from_websites()
```

#### Important Considerations:

**Legal & Ethical:**
- ✅ Check website's robots.txt file
- ✅ Review Terms of Service
- ✅ Respect rate limits
- ✅ Add delays between requests
- ✅ Use appropriate User-Agent
- ❌ Don't scrape copyrighted content
- ❌ Don't overload servers

**Technical:**
- Add error handling for network issues
- Implement retry logic
- Cache results to reduce requests
- Handle different HTML structures
- Deal with JavaScript-rendered content (use Selenium if needed)

---

### Option 2: Use Career APIs

Instead of scraping, use official APIs:

#### 1. O*NET Web Services API (Recommended)
**Free government API for career data**

```python
import requests

def get_career_from_onet(self):
    """Get career data from O*NET API"""
    # Register for free API key at: https://services.onetcenter.org/
    api_key = 'YOUR_API_KEY'
    
    # Search for occupation
    search_url = f"https://services.onetcenter.org/ws/online/search"
    params = {
        'keyword': self.career_name,
        'client': api_key
    }
    
    response = requests.get(search_url, params=params)
    if response.status_code == 200:
        data = response.json()
        # Process occupation data
        # Extract work context, abilities, etc.
        return self._process_onet_data(data)
    
    return self._generate_sample_data()
```

**O*NET provides:**
- Work activities
- Work context (stress, pace, etc.)
- Skills required
- Work values
- Job outlook

**Get API Key:** https://services.onetcenter.org/

#### 2. Bureau of Labor Statistics API
**Free government API**

```python
def get_career_from_bls(self):
    """Get career data from BLS API"""
    # No API key required for basic access
    base_url = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
    
    # Find occupation code first
    # Then query for data
    # Process statistics
```

**BLS provides:**
- Employment statistics
- Wage data
- Job outlook
- Work environment

**Documentation:** https://www.bls.gov/developers/

#### 3. Adzuna Job Search API
**Job listings API**

```python
def get_career_from_adzuna(self):
    """Get career data from Adzuna API"""
    app_id = 'YOUR_APP_ID'
    app_key = 'YOUR_APP_KEY'
    
    url = f"https://api.adzuna.com/v1/api/jobs/us/search/1"
    params = {
        'app_id': app_id,
        'app_key': app_key,
        'what': self.career_name,
        'results_per_page': 50
    }
    
    response = requests.get(url, params=params)
    if response.status_code == 200:
        jobs = response.json()['results']
        # Analyze job descriptions
        descriptions = [job['description'] for job in jobs]
        return ' '.join(descriptions)
```

**Get API Key:** https://developer.adzuna.com/

---

### Option 3: Use Google Custom Search API

Search for career information across multiple websites:

```python
def search_with_google(self):
    """Use Google Custom Search API"""
    api_key = 'YOUR_GOOGLE_API_KEY'
    search_engine_id = 'YOUR_SEARCH_ENGINE_ID'
    
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        'key': api_key,
        'cx': search_engine_id,
        'q': f"{self.career_name} work stress balance pressure"
    }
    
    response = requests.get(url, params=params)
    if response.status_code == 200:
        results = response.json()['items']
        # Extract snippets and descriptions
        text = ' '.join([item['snippet'] for item in results])
        return text
```

**Setup:**
1. Get API key: https://developers.google.com/custom-search/v1/overview
2. Create custom search engine: https://cse.google.com/

---

### Option 4: Hybrid Approach (Recommended)

Combine multiple sources for best results:

```python
def collect_and_analyze(self):
    """Hybrid approach using multiple sources"""
    text_sources = []
    
    # Try API first (most reliable)
    try:
        onet_data = self.get_career_from_onet()
        if onet_data:
            text_sources.append(onet_data)
    except:
        pass
    
    # Try web scraping as backup
    try:
        scraped_data = self._scrape_from_websites()
        if scraped_data:
            text_sources.append(scraped_data)
    except:
        pass
    
    # Use sample data as last resort
    if not text_sources:
        text_sources.append(self._generate_sample_data())
    
    # Combine all sources
    combined_text = ' '.join(text_sources)
    
    # Analyze the combined text
    metrics = self.analyze_text(combined_text)
    return metrics
```

---

## Implementation Checklist

### Before You Start:
- [ ] Decide which data source to use
- [ ] Check legal requirements (ToS, robots.txt)
- [ ] Get necessary API keys
- [ ] Test with a few careers first
- [ ] Implement error handling
- [ ] Add rate limiting
- [ ] Set up caching

### For Web Scraping:
- [ ] Install required packages (already in requirements.txt)
- [ ] Identify target websites
- [ ] Inspect HTML structure
- [ ] Write CSS selectors
- [ ] Test scraping logic
- [ ] Handle errors gracefully
- [ ] Add delays between requests
- [ ] Implement retry logic

### For APIs:
- [ ] Register for API keys
- [ ] Read API documentation
- [ ] Understand rate limits
- [ ] Test API endpoints
- [ ] Handle API errors
- [ ] Cache responses
- [ ] Monitor usage

---

## Code Examples

### Example 1: Scrape from BLS.gov

```python
def scrape_bls_career(self):
    """Scrape Bureau of Labor Statistics"""
    career_slug = self.career_name.lower().replace(' ', '-')
    url = f"https://www.bls.gov/ooh/{career_slug}.htm"
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract work environment section
            work_env = soup.find('div', id='work-environment')
            if work_env:
                text = work_env.get_text()
                return text
    except:
        pass
    
    return None
```

### Example 2: Use O*NET API

```python
def get_onet_data(self):
    """Get data from O*NET API"""
    api_key = 'YOUR_KEY'
    
    # Step 1: Search for occupation
    search_url = "https://services.onetcenter.org/ws/online/search"
    response = requests.get(search_url, params={
        'keyword': self.career_name,
        'client': api_key
    })
    
    if response.status_code == 200:
        results = response.json()
        if results.get('occupation'):
            onet_code = results['occupation'][0]['code']
            
            # Step 2: Get work context
            context_url = f"https://services.onetcenter.org/ws/online/occupations/{onet_code}/work_context"
            context_response = requests.get(context_url, params={'client': api_key})
            
            if context_response.status_code == 200:
                context_data = context_response.json()
                # Process work context data
                return self._process_work_context(context_data)
    
    return None
```

---

## Recommended Approach

**For Production Use:**

1. **Primary**: Use O*NET API (free, reliable, comprehensive)
2. **Secondary**: Scrape BLS.gov (government data, stable structure)
3. **Fallback**: Use sample data (always works)

**Implementation:**

```python
def collect_and_analyze(self):
    """Production-ready data collection"""
    
    # Try O*NET API first
    text = self.get_onet_data()
    
    # If API fails, try scraping BLS
    if not text:
        text = self.scrape_bls_career()
    
    # If scraping fails, use sample data
    if not text:
        text = self._generate_sample_data()
    
    # Analyze and return metrics
    return self.analyze_text(text)
```

---

## Testing Your Implementation

```python
# Test in Django shell
python manage.py shell

from careers.scraper import CareerDataScraper

# Test with a career
scraper = CareerDataScraper("Software Engineer")
metrics = scraper.collect_and_analyze()
print(metrics)
```

---

## Performance Optimization

### Caching Results

```python
from django.core.cache import cache

def collect_and_analyze(self):
    """Collect with caching"""
    cache_key = f"career_data_{self.career_name}"
    
    # Check cache first
    cached_data = cache.get(cache_key)
    if cached_data:
        return cached_data
    
    # Collect fresh data
    text = self.search_career_info()
    metrics = self.analyze_text(text)
    
    # Cache for 7 days
    cache.set(cache_key, metrics, 60*60*24*7)
    
    return metrics
```

### Rate Limiting

```python
import time

def _scrape_with_rate_limit(self, urls):
    """Scrape with delays"""
    results = []
    for url in urls:
        data = self._scrape_single_url(url)
        results.append(data)
        time.sleep(2)  # 2 second delay between requests
    return results
```

---

## Legal Compliance

### Check robots.txt

```python
from urllib.robotparser import RobotFileParser

def can_scrape(url):
    """Check if scraping is allowed"""
    rp = RobotFileParser()
    rp.set_url(f"{url}/robots.txt")
    rp.read()
    return rp.can_fetch("*", url)
```

### Respect Terms of Service

Always:
- Read and follow website ToS
- Use official APIs when available
- Don't scrape personal data
- Don't overload servers
- Attribute sources properly

---

## Summary

**Current Implementation**: Sample data (safe, reliable, fast)

**To Enable Real Scraping**:
1. Choose a data source (API recommended)
2. Get necessary credentials
3. Update `scraper.py`
4. Test thoroughly
5. Handle errors gracefully
6. Monitor performance

**Best Practice**: Use APIs (O*NET, BLS) instead of scraping for legal and reliability reasons.
