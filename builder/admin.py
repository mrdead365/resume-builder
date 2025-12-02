"""
Admin configuration for the Resume Builder app.
"""
from django.contrib import admin
from .models import (
    Resume, Education, Experience, Skill, ResumeSkill,
    Project, Certification, Language
)


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'template', 'full_name', 'email', 'created_at', 'ats_score']
    list_filter = ['template', 'created_at', 'user']
    search_fields = ['title', 'full_name', 'email', 'user__username']
    readonly_fields = ['created_at', 'updated_at', 'last_ats_analysis']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'title', 'template')
        }),
        ('Personal Information', {
            'fields': ('full_name', 'professional_title', 'email', 'phone', 'address',
                      'linkedin', 'github', 'portfolio')
        }),
        ('Summary', {
            'fields': ('summary',)
        }),
        ('ATS Analytics', {
            'fields': ('ats_score', 'last_ats_analysis')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['institution', 'degree', 'resume', 'start_date', 'end_date']
    list_filter = ['start_date', 'end_date']
    search_fields = ['institution', 'degree', 'resume__title']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['position', 'company', 'resume', 'start_date', 'end_date', 'is_current']
    list_filter = ['is_current', 'start_date', 'end_date']
    search_fields = ['position', 'company', 'resume__title']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name']
    search_fields = ['name']


@admin.register(ResumeSkill)
class ResumeSkillAdmin(admin.ModelAdmin):
    list_display = ['resume', 'skill', 'category']
    list_filter = ['category']
    search_fields = ['resume__title', 'skill__name']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'resume', 'order']
    list_filter = ['resume']
    search_fields = ['title', 'resume__title']


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ['name', 'issuer', 'resume', 'issue_date']
    list_filter = ['issue_date']
    search_fields = ['name', 'issuer', 'resume__title']


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'proficiency', 'resume']
    list_filter = ['proficiency']
    search_fields = ['name', 'resume__title']

