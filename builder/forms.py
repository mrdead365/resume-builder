"""
Forms for the Resume Builder application.
"""
from django import forms
from django.forms import inlineformset_factory, formset_factory
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit, HTML, Fieldset
from .models import Resume, Education, Experience, Project, Certification, Language, Skill, ResumeSkill


class ResumeForm(forms.ModelForm):
    """Main resume form."""
    
    class Meta:
        model = Resume
        fields = [
            'title', 'template', 'full_name', 'professional_title', 'email',
            'phone', 'address', 'linkedin', 'github', 'portfolio', 'summary'
        ]
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 5}),
            'address': forms.Textarea(attrs={'rows': 2}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Fieldset(
                'Basic Information',
                Row(
                    Column('title', css_class='form-group col-md-8'),
                    Column('template', css_class='form-group col-md-4'),
                ),
            ),
            Fieldset(
                'Personal Information',
                Row(
                    Column('full_name', css_class='form-group col-md-6'),
                    Column('professional_title', css_class='form-group col-md-6'),
                ),
                Row(
                    Column('email', css_class='form-group col-md-6'),
                    Column('phone', css_class='form-group col-md-6'),
                ),
                'address',
                Row(
                    Column('linkedin', css_class='form-group col-md-4'),
                    Column('github', css_class='form-group col-md-4'),
                    Column('portfolio', css_class='form-group col-md-4'),
                ),
            ),
            Fieldset(
                'Summary/Objective',
                'summary',
            ),
        )
        self.helper.form_tag = False  # Don't render form tag, we'll do it manually
        self.helper.disable_csrf = True  # We'll handle CSRF in template


class EducationForm(forms.ModelForm):
    """Education form for inline formset."""
    
    class Meta:
        model = Education
        fields = ['institution', 'degree', 'field_of_study', 'start_date', 'end_date', 'is_current', 'description', 'order']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3}),
            'order': forms.HiddenInput(),
        }


class ExperienceForm(forms.ModelForm):
    """Experience form for inline formset."""
    
    class Meta:
        model = Experience
        fields = ['company', 'position', 'start_date', 'end_date', 'is_current', 'description', 'order']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4}),
            'order': forms.HiddenInput(),
        }


class ProjectForm(forms.ModelForm):
    """Project form for inline formset."""
    
    class Meta:
        model = Project
        fields = ['title', 'description', 'link', 'technologies', 'order']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'order': forms.HiddenInput(),
        }


class CertificationForm(forms.ModelForm):
    """Certification form for inline formset."""
    
    class Meta:
        model = Certification
        fields = ['name', 'issuer', 'issue_date', 'expiry_date', 'credential_id', 'credential_url', 'order']
        widgets = {
            'issue_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'order': forms.HiddenInput(),
        }


class LanguageForm(forms.ModelForm):
    """Language form for inline formset."""
    
    class Meta:
        model = Language
        fields = ['name', 'proficiency', 'order']
        widgets = {
            'order': forms.HiddenInput(),
        }


class SkillsForm(forms.Form):
    """Form for managing skills."""
    skills = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'Enter skills separated by commas (e.g., Python, Django, JavaScript, React)'
        }),
        help_text="Enter skills separated by commas"
    )


class ATSAnalysisForm(forms.Form):
    """Form for ATS analysis."""
    job_description = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 10,
            'placeholder': 'Paste the job description here...'
        }),
        help_text="Paste the complete job description to analyze your resume compatibility"
    )

