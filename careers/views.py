from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.http import JsonResponse
from .models import Job, JobMetrics, UserResponse, ComparisonHistory
from .scraper import CareerDataScraper
from .question_generator import DynamicQuestionGenerator
import json

def home(request):
    """Home page view"""
    return render(request, 'careers/home.html')

def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'careers/register.html', {'form': form})

def login_view(request):
    """User login view"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'careers/login.html', {'form': form})

def logout_view(request):
    """User logout view"""
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')

def search_career(request):
    """Career search page"""
    return render(request, 'careers/search.html')

def job_details(request, job_name):
    """Display job details and metrics"""
    # Check if job exists in database (case-insensitive, get first match)
    try:
        job = Job.objects.filter(name__iexact=job_name).first()
        if job:
            metrics = job.metrics
        else:
            # Job not in database - scrape and analyze
            scraper = CareerDataScraper(job_name)
            metrics_data = scraper.collect_and_analyze()
            
            # Create job and metrics
            job = Job.objects.create(name=job_name)
            metrics = JobMetrics.objects.create(
                job=job,
                stress_level=metrics_data['stress_level'],
                work_life_balance=metrics_data['work_life_balance'],
                mental_pressure=metrics_data['mental_pressure'],
                description=metrics_data['description'],
                skills=metrics_data.get('skills', [])  # Save skills
            )
    except Exception as e:
        # If any error occurs, create new job
        scraper = CareerDataScraper(job_name)
        metrics_data = scraper.collect_and_analyze()
        
        # Create job and metrics
        job = Job.objects.create(name=job_name)
        metrics = JobMetrics.objects.create(
            job=job,
            stress_level=metrics_data['stress_level'],
            work_life_balance=metrics_data['work_life_balance'],
            mental_pressure=metrics_data['mental_pressure'],
            description=metrics_data['description'],
            skills=metrics_data.get('skills', [])  # Save skills
        )
    
    # Check if user has taken the test
    user_response = None
    if request.user.is_authenticated:
        try:
            user_response = UserResponse.objects.get(user=request.user, job=job)
        except UserResponse.DoesNotExist:
            pass
    
    context = {
        'job': job,
        'metrics': metrics,
        'user_response': user_response
    }
    return render(request, 'careers/job_details.html', context)

@login_required
def suitability_test(request, job_id):
    """Suitability test view"""
    job = get_object_or_404(Job, id=job_id)
    metrics = job.metrics
    
    # Generate dynamic questions
    generator = DynamicQuestionGenerator(metrics)
    questions = generator.generate_questions()
    
    if request.method == 'POST':
        # Collect answers
        answers = {}
        for i, question in enumerate(questions):
            answer = request.POST.get(f'question_{i}')
            answers[question] = answer
        
        # Calculate fit score
        fit_score = generator.calculate_fit_score(answers)
        
        # Save or update user response
        user_response, created = UserResponse.objects.update_or_create(
            user=request.user,
            job=job,
            defaults={
                'answers': answers,
                'fit_score': fit_score
            }
        )
        
        return redirect('test_result', job_id=job.id)
    
    context = {
        'job': job,
        'questions': questions
    }
    return render(request, 'careers/suitability_test.html', context)

@login_required
def test_result(request, job_id):
    """Display test results"""
    job = get_object_or_404(Job, id=job_id)
    user_response = get_object_or_404(UserResponse, user=request.user, job=job)
    metrics = job.metrics
    
    # Determine suitability level
    if user_response.fit_score >= 80:
        suitability = 'Highly Suitable'
        suitability_class = 'success'
    elif user_response.fit_score >= 50:
        suitability = 'Moderately Suitable'
        suitability_class = 'warning'
    else:
        suitability = 'Low Suitability'
        suitability_class = 'danger'
    
    context = {
        'job': job,
        'metrics': metrics,
        'user_response': user_response,
        'suitability': suitability,
        'suitability_class': suitability_class
    }
    return render(request, 'careers/test_result.html', context)

@login_required
def add_to_compare(request, job_id):
    """Add job to comparison list"""
    if 'compare_list' not in request.session:
        request.session['compare_list'] = []
    
    compare_list = request.session['compare_list']
    
    if job_id not in compare_list:
        if len(compare_list) < 3:
            compare_list.append(job_id)
            request.session['compare_list'] = compare_list
            messages.success(request, 'Career added to comparison list!')
        else:
            messages.warning(request, 'You can only compare up to 3 careers at once.')
    else:
        messages.info(request, 'Career already in comparison list.')
    
    return redirect('job_details', job_name=Job.objects.get(id=job_id).name)

@login_required
def remove_from_compare(request, job_id):
    """Remove job from comparison list"""
    if 'compare_list' in request.session:
        compare_list = request.session['compare_list']
        if job_id in compare_list:
            compare_list.remove(job_id)
            request.session['compare_list'] = compare_list
            messages.success(request, 'Career removed from comparison list.')
    
    return redirect('compare_careers')

@login_required
def compare_careers(request):
    """Compare multiple careers"""
    compare_list = request.session.get('compare_list', [])
    
    if not compare_list:
        messages.info(request, 'No careers in comparison list. Add some careers first!')
        return redirect('search_career')
    
    jobs = Job.objects.filter(id__in=compare_list).prefetch_related('metrics')
    
    # Save comparison history
    if jobs.exists():
        ComparisonHistory.objects.create(
            user=request.user,
            careers_compared=[job.name for job in jobs]
        )
    
    # Determine best career (lowest stress + highest work-life balance)
    best_career = None
    best_score = -999
    
    for job in jobs:
        # Score = work_life_balance - stress_level (higher is better)
        score = job.metrics.work_life_balance - job.metrics.stress_level
        if score > best_score:
            best_score = score
            best_career = job
    
    # Generate recommendations for each career
    recommendations = {}
    for job in jobs:
        stress = job.metrics.stress_level
        balance = job.metrics.work_life_balance
        
        if stress >= 7 and balance <= 5:
            recommendations[job.id] = 'Demanding Career'
        elif stress <= 5 and balance >= 7:
            recommendations[job.id] = 'Lifestyle Friendly Career'
        else:
            recommendations[job.id] = 'Balanced Career'
    
    context = {
        'jobs': jobs,
        'best_career': best_career,
        'recommendations': recommendations
    }
    return render(request, 'careers/compare.html', context)

@login_required
def clear_compare_list(request):
    """Clear comparison list"""
    request.session['compare_list'] = []
    messages.success(request, 'Comparison list cleared.')
    return redirect('search_career')
