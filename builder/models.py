"""
Models for the Resume Builder application.
"""
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Resume(models.Model):
    """Main Resume model containing personal information and summary."""
    TEMPLATE_CHOICES = [
        ('classic', 'Classic Clean'),
        ('modern', 'Modern Gradient'),
        ('professional', 'Professional Two-Column'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    title = models.CharField(max_length=200, help_text="Resume title/name")
    template = models.CharField(max_length=20, choices=TEMPLATE_CHOICES, default='classic')
    
    # Personal Information
    full_name = models.CharField(max_length=200)
    professional_title = models.CharField(max_length=200, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    portfolio = models.URLField(blank=True)
    
    # Summary/Objective
    summary = models.TextField(blank=True, help_text="Professional summary or objective")
    
    # ATS Score (stored for analytics)
    ats_score = models.FloatField(default=0.0, blank=True, null=True)
    last_ats_analysis = models.DateTimeField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"
    
    def get_absolute_url(self):
        return reverse('resume_detail', kwargs={'pk': self.pk})


class Education(models.Model):
    """Education entries for a resume."""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=200)
    degree = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200, blank=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-end_date', '-start_date']
    
    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Experience(models.Model):
    """Work experience entries for a resume."""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=200)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField(help_text="Job responsibilities and achievements")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-end_date', '-start_date']
    
    def __str__(self):
        return f"{self.position} at {self.company}"


class Skill(models.Model):
    """Skills model for many-to-many relationship."""
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name


class ResumeSkill(models.Model):
    """Intermediate model for Resume-Skill relationship with category."""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='resume_skills')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    category = models.CharField(max_length=50, blank=True, help_text="e.g., Programming, Design, Tools")
    
    class Meta:
        unique_together = ['resume', 'skill']
    
    def __str__(self):
        return f"{self.resume.title} - {self.skill.name}"


class Project(models.Model):
    """Project entries for a resume."""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    description = models.TextField()
    link = models.URLField(blank=True)
    technologies = models.CharField(max_length=500, blank=True, help_text="Comma-separated technologies")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.title} - {self.resume.title}"


class Certification(models.Model):
    """Certification entries for a resume."""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='certifications')
    name = models.CharField(max_length=200)
    issuer = models.CharField(max_length=200, blank=True)
    issue_date = models.DateField(blank=True, null=True)
    expiry_date = models.DateField(blank=True, null=True)
    credential_id = models.CharField(max_length=100, blank=True)
    credential_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-issue_date']
    
    def __str__(self):
        return f"{self.name} - {self.resume.title}"


class Language(models.Model):
    """Language entries for a resume."""
    PROFICIENCY_CHOICES = [
        ('native', 'Native'),
        ('fluent', 'Fluent'),
        ('intermediate', 'Intermediate'),
        ('basic', 'Basic'),
    ]
    
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='languages')
    name = models.CharField(max_length=100)
    proficiency = models.CharField(max_length=20, choices=PROFICIENCY_CHOICES, default='intermediate')
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.name} ({self.proficiency}) - {self.resume.title}"

