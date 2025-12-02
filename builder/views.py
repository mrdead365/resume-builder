"""
Views for the Resume Builder application.
Improved with better logic, separation of concerns, and efficiency.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import HttpResponse, JsonResponse
from django.views.decorators.http import require_http_methods
from django.template.loader import render_to_string
from django.db import transaction
from .models import (
    Resume, Education, Experience, Project, Certification,
    Language, Skill, ResumeSkill
)
from .forms import (
    ResumeForm, EducationForm, ExperienceForm, ProjectForm,
    CertificationForm, LanguageForm, SkillsForm, ATSAnalysisForm
)
from .utils import analyze_resume_ats


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def _process_skills(resume, skills_text):
    """Helper function to process and save skills."""
    if not skills_text:
        return
    
    skills_list = [s.strip() for s in skills_text.split(',') if s.strip()]
    for skill_name in skills_list:
        skill, _ = Skill.objects.get_or_create(name=skill_name)
        ResumeSkill.objects.get_or_create(resume=resume, skill=skill)


def _process_formset(resume, formset_name, model_class, post_data):
    """Helper function to process inline formsets."""
    count = int(post_data.get(f'{formset_name}-TOTAL_FORMS', 0))
    field_mapping = {
        'education': {
            'required_field': 'institution',
            'fields': ['institution', 'degree', 'field_of_study', 'start_date', 
                      'end_date', 'is_current', 'description']
        },
        'experience': {
            'required_field': 'company',
            'fields': ['company', 'position', 'start_date', 'end_date', 
                      'is_current', 'description']
        },
        'project': {
            'required_field': 'title',
            'fields': ['title', 'description', 'link', 'technologies']
        },
        'certification': {
            'required_field': 'name',
            'fields': ['name', 'issuer', 'issue_date', 'expiry_date', 
                      'credential_id', 'credential_url']
        },
        'language': {
            'required_field': 'name',
            'fields': ['name', 'proficiency']
        }
    }
    
    config = field_mapping.get(formset_name)
    if not config:
        return
    
    for i in range(count):
        required_value = post_data.get(f'{formset_name}-{i}-{config["required_field"]}')
        if not required_value:
            continue
        
        data = {}
        for field in config['fields']:
            value = post_data.get(f'{formset_name}-{i}-{field}', '')
            if field in ['start_date', 'end_date', 'issue_date', 'expiry_date']:
                data[field] = value or None
            elif field == 'is_current':
                data[field] = value == 'on'
            else:
                data[field] = value
        
        data['resume'] = resume
        data['order'] = i
        model_class.objects.create(**data)


def _clear_resume_related_data(resume):
    """Helper function to clear all related data for a resume."""
    resume.educations.all().delete()
    resume.experiences.all().delete()
    resume.projects.all().delete()
    resume.certifications.all().delete()
    resume.languages.all().delete()
    resume.resume_skills.all().delete()


def _get_resume_with_relations(pk, user):
    """Get resume with optimized queries."""
    return get_object_or_404(
        Resume.objects.prefetch_related(
            'educations',
            'experiences',
            'projects',
            'certifications',
            'languages',
            'resume_skills__skill'
        ),
        pk=pk,
        user=user
    )


# ============================================================================
# AUTHENTICATION VIEWS
# ============================================================================

def register_view(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect('builder:dashboard')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            login(request, user)
            return redirect('builder:dashboard')
    else:
        form = UserCreationForm()
    
    return render(request, 'builder/register.html', {'form': form})


# ============================================================================
# DASHBOARD VIEW
# ============================================================================

@login_required
def dashboard_view(request):
    """User dashboard showing all resumes with optimized queries."""
    resumes = Resume.objects.filter(user=request.user).select_related('user').order_by('-updated_at')
    
    context = {
        'resumes': resumes,
    }
    return render(request, 'builder/dashboard.html', context)


# ============================================================================
# RESUME CRUD VIEWS
# ============================================================================

@login_required
@transaction.atomic
def resume_create_view(request):
    """Create a new resume with all related data."""
    if request.method == 'POST':
        resume_form = ResumeForm(request.POST)
        if resume_form.is_valid():
            resume = resume_form.save(commit=False)
            resume.user = request.user
            resume.save()
            
            # Process all related data
            _process_skills(resume, request.POST.get('skills', ''))
            _process_formset(resume, 'education', Education, request.POST)
            _process_formset(resume, 'experience', Experience, request.POST)
            _process_formset(resume, 'project', Project, request.POST)
            _process_formset(resume, 'certification', Certification, request.POST)
            _process_formset(resume, 'language', Language, request.POST)
            
            messages.success(request, 'Resume created successfully!')
            return redirect('builder:resume_detail', pk=resume.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        resume_form = ResumeForm()
        skills_form = SkillsForm()
    
    context = {
        'resume_form': resume_form,
        'skills_form': skills_form,
        'resume': None,
    }
    return render(request, 'builder/resume_form.html', context)


@login_required
def resume_detail_view(request, pk):
    """View resume details with optimized queries."""
    resume = _get_resume_with_relations(pk, request.user)
    
    context = {
        'resume': resume,
    }
    return render(request, 'builder/resume_detail.html', context)


@login_required
@transaction.atomic
def resume_edit_view(request, pk):
    """Edit an existing resume with all related data."""
    resume = _get_resume_with_relations(pk, request.user)
    
    if request.method == 'POST':
        resume_form = ResumeForm(request.POST, instance=resume)
        if resume_form.is_valid():
            resume = resume_form.save()
            
            # Clear existing related data
            _clear_resume_related_data(resume)
            
            # Process all related data
            _process_skills(resume, request.POST.get('skills', ''))
            _process_formset(resume, 'education', Education, request.POST)
            _process_formset(resume, 'experience', Experience, request.POST)
            _process_formset(resume, 'project', Project, request.POST)
            _process_formset(resume, 'certification', Certification, request.POST)
            _process_formset(resume, 'language', Language, request.POST)
            
            messages.success(request, 'Resume updated successfully!')
            return redirect('builder:resume_detail', pk=resume.pk)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        resume_form = ResumeForm(instance=resume)
        skills_list = [rs.skill.name for rs in resume.resume_skills.all()]
        skills_form = SkillsForm(initial={'skills': ', '.join(skills_list)})
    
    context = {
        'resume': resume,
        'resume_form': resume_form,
        'skills_form': skills_form,
        'educations': resume.educations.all(),
        'experiences': resume.experiences.all(),
        'projects': resume.projects.all(),
        'certifications': resume.certifications.all(),
        'languages': resume.languages.all(),
    }
    return render(request, 'builder/resume_form.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def resume_delete_view(request, pk):
    """Delete a resume."""
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    
    if request.method == 'POST':
        resume.delete()
        messages.success(request, 'Resume deleted successfully!')
        return redirect('builder:dashboard')
    
    return render(request, 'builder/resume_confirm_delete.html', {'resume': resume})


# ============================================================================
# RESUME PREVIEW & PDF VIEWS
# ============================================================================

@login_required
def resume_preview_view(request, pk):
    """Preview resume in selected template."""
    resume = _get_resume_with_relations(pk, request.user)
    template_name = f'builder/templates/template_{resume.template}.html'
    
    # Check if print mode is requested
    if request.GET.get('print'):
        context = {
            'resume': resume,
            'template_name': template_name,
        }
        return render(request, 'builder/print_resume.html', context)
    
    context = {'resume': resume}
    return render(request, template_name, context)


@login_required
def resume_pdf_view(request, pk):
    """Generate and download resume as PDF - uses same template as preview for exact match."""
    resume = _get_resume_with_relations(pk, request.user)
    
    # Use the EXACT same template as preview
    selected_template = f'builder/templates/template_{resume.template}.html'
    context = {'resume': resume}
    
    # Try WeasyPrint first (best HTML/CSS support - matches preview exactly)
    try:
        from weasyprint import HTML
        html_string = render_to_string(selected_template, context)
        html = HTML(string=html_string, base_url=request.build_absolute_uri())
        pdf_file = html.write_pdf()
        
        response = HttpResponse(pdf_file, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{resume.title}_resume.pdf"'
        return response
    except (ImportError, OSError, Exception) as e:
        # WeasyPrint not available or failed - try xhtml2pdf with PDF-optimized templates
        pass
    
    # Use xhtml2pdf with PDF-optimized templates (table-based, no CSS Grid)
    pdf_optimized_templates = {
        'professional': 'builder/templates/template_professional_pdf.html',
        'modern': 'builder/templates/template_modern_pdf.html',
        'classic': 'builder/templates/template_classic.html',
    }
    pdf_template = pdf_optimized_templates.get(resume.template, selected_template)
    
    try:
        from xhtml2pdf import pisa
        from io import BytesIO
        
        html_string = render_to_string(pdf_template, context)
        result = BytesIO()
        pdf = pisa.pisaDocument(
            BytesIO(html_string.encode("UTF-8")), 
            result,
            encoding='UTF-8',
            link_callback=None
        )
        
        if not pdf.err:
            response = HttpResponse(result.getvalue(), content_type='application/pdf')
            response['Content-Disposition'] = f'attachment; filename="{resume.title}_resume.pdf"'
            return response
    except ImportError:
        # xhtml2pdf not installed - try ReportLab as fallback
        pass
    except Exception as e:
        # xhtml2pdf failed - try ReportLab as fallback
        pass
    
    # Fallback to ReportLab (programmatic - won't match exactly but will work)
    try:
        from .pdf_generator import create_resume_pdf, create_professional_resume_pdf
        
        if resume.template == 'professional':
            pdf_buffer = create_professional_resume_pdf(resume)
        else:
            pdf_buffer = create_resume_pdf(resume)
        
        response = HttpResponse(pdf_buffer.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="{resume.title}_resume.pdf"'
        return response
    except ImportError:
        messages.warning(
            request,
            'PDF generation requires xhtml2pdf or ReportLab. '
            '💡 Use the "Print to PDF" button for exact preview match! '
            'Or install: pip install xhtml2pdf reportlab'
        )
        return redirect('builder:resume_detail', pk=pk)
    except Exception as e:
        import logging
        logger = logging.getLogger(__name__)
        logger.error(f"PDF generation error: {str(e)}", exc_info=True)
        messages.error(
            request, 
            f'Error generating PDF: {str(e)}. Please try the "Print to PDF" button for exact preview match.'
        )
        return redirect('builder:resume_detail', pk=pk)


# ============================================================================
# ATS ANALYZER VIEWS
# ============================================================================

@login_required
def ats_analyzer_view(request, pk):
    """ATS Analyzer view for resume compatibility."""
    resume = _get_resume_with_relations(pk, request.user)
    
    if request.method == 'POST':
        form = ATSAnalysisForm(request.POST)
        if form.is_valid():
            job_description = form.cleaned_data['job_description']
            analysis_result = analyze_resume_ats(resume, job_description)
            
            # Save ATS score
            resume.ats_score = analysis_result['match_percentage']
            resume.save(update_fields=['ats_score'])
            
            context = {
                'resume': resume,
                'form': form,
                'analysis': analysis_result,
            }
            return render(request, 'builder/ats_analyzer.html', context)
    else:
        form = ATSAnalysisForm()
    
    context = {
        'resume': resume,
        'form': form,
    }
    return render(request, 'builder/ats_analyzer.html', context)


@login_required
@require_http_methods(["POST"])
def ats_score_api(request, pk):
    """API endpoint for ATS score calculation."""
    resume = _get_resume_with_relations(pk, request.user)
    job_description = request.POST.get('job_description', '')
    
    if not job_description:
        return JsonResponse({'error': 'Job description is required'}, status=400)
    
    analysis_result = analyze_resume_ats(resume, job_description)
    
    # Save ATS score
    resume.ats_score = analysis_result['match_percentage']
    resume.save(update_fields=['ats_score'])
    
    return JsonResponse(analysis_result)
