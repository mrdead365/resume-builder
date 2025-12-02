"""
URL configuration for the builder app.
Clean and organized URL patterns.
"""
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'builder'

urlpatterns = [
    # Authentication URLs
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='builder/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Dashboard
    path('', views.dashboard_view, name='dashboard'),
    
    # Resume CRUD URLs
    path('resume/create/', views.resume_create_view, name='resume_create'),
    path('resume/<int:pk>/', views.resume_detail_view, name='resume_detail'),
    path('resume/<int:pk>/edit/', views.resume_edit_view, name='resume_edit'),
    path('resume/<int:pk>/delete/', views.resume_delete_view, name='resume_delete'),
    
    # Resume Preview & Export URLs
    path('resume/<int:pk>/preview/', views.resume_preview_view, name='resume_preview'),
    path('resume/<int:pk>/pdf/', views.resume_pdf_view, name='resume_pdf'),
    
    # ATS Analyzer URLs
    path('resume/<int:pk>/ats/', views.ats_analyzer_view, name='ats_analyzer'),
    path('api/resume/<int:pk>/ats-score/', views.ats_score_api, name='ats_score_api'),
]
