from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('search/', views.search_career, name='search_career'),
    path('job/<str:job_name>/', views.job_details, name='job_details'),
    path('test/<int:job_id>/', views.suitability_test, name='suitability_test'),
    path('result/<int:job_id>/', views.test_result, name='test_result'),
    path('add-compare/<int:job_id>/', views.add_to_compare, name='add_to_compare'),
    path('remove-compare/<int:job_id>/', views.remove_from_compare, name='remove_from_compare'),
    path('compare/', views.compare_careers, name='compare_careers'),
    path('clear-compare/', views.clear_compare_list, name='clear_compare_list'),
]
