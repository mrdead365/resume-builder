"""
Utility functions for the Resume Builder application.
"""
import re
from collections import Counter
from difflib import SequenceMatcher


def extract_keywords(text):
    """
    Extract keywords from text by removing common stop words and
    returning significant terms.
    """
    if not text:
        return set()
    
    # Convert to lowercase and remove special characters
    text = re.sub(r'[^\w\s]', ' ', text.lower())
    
    # Common stop words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
        'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
        'should', 'could', 'may', 'might', 'must', 'can', 'this', 'that',
        'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they',
        'what', 'which', 'who', 'when', 'where', 'why', 'how', 'all', 'each',
        'every', 'both', 'few', 'more', 'most', 'other', 'some', 'such',
        'only', 'own', 'same', 'so', 'than', 'too', 'very', 'just', 'now'
    }
    
    # Split into words and filter
    words = text.split()
    keywords = {word for word in words if len(word) > 2 and word not in stop_words}
    
    return keywords


def analyze_resume_ats(resume, job_description):
    """
    Analyze resume compatibility with job description using keyword matching
    and basic NLP techniques.
    
    Returns a dictionary with:
    - match_percentage: Overall compatibility score (0-100)
    - matched_keywords: Keywords found in both resume and job description
    - missing_keywords: Important keywords from job description not in resume
    - strength_areas: Categories where resume is strong
    - recommendations: Suggestions for improvement
    """
    # Extract resume text
    resume_text_parts = [
        resume.full_name or '',
        resume.professional_title or '',
        resume.summary or '',
    ]
    
    # Add education
    for edu in resume.educations.all():
        resume_text_parts.append(edu.institution or '')
        resume_text_parts.append(edu.degree or '')
        resume_text_parts.append(edu.field_of_study or '')
        resume_text_parts.append(edu.description or '')
    
    # Add experience
    for exp in resume.experiences.all():
        resume_text_parts.append(exp.company or '')
        resume_text_parts.append(exp.position or '')
        resume_text_parts.append(exp.description or '')
    
    # Add projects
    for proj in resume.projects.all():
        resume_text_parts.append(proj.title or '')
        resume_text_parts.append(proj.description or '')
        resume_text_parts.append(proj.technologies or '')
    
    # Add skills
    for rs in resume.resume_skills.all():
        resume_text_parts.append(rs.skill.name)
    
    resume_text = ' '.join(resume_text_parts)
    
    # Extract keywords
    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_description)
    
    # Calculate matches
    matched_keywords = resume_keywords.intersection(job_keywords)
    missing_keywords = job_keywords - resume_keywords
    
    # Calculate match percentage
    if len(job_keywords) > 0:
        match_percentage = (len(matched_keywords) / len(job_keywords)) * 100
    else:
        match_percentage = 0
    
    # Categorize keywords
    tech_keywords = {'python', 'javascript', 'java', 'react', 'django', 'node', 'sql', 
                     'html', 'css', 'git', 'docker', 'aws', 'api', 'rest', 'graphql'}
    soft_skills = {'leadership', 'communication', 'teamwork', 'problem', 'solving', 
                   'collaboration', 'management', 'analytical', 'creative'}
    experience_keywords = {'experience', 'years', 'worked', 'developed', 'implemented', 
                          'managed', 'led', 'created', 'designed'}
    
    matched_tech = matched_keywords.intersection(tech_keywords)
    matched_soft = matched_keywords.intersection(soft_skills)
    matched_exp = matched_keywords.intersection(experience_keywords)
    
    # Determine strength areas
    strength_areas = []
    if len(matched_tech) > 3:
        strength_areas.append('Technical Skills')
    if len(matched_soft) > 2:
        strength_areas.append('Soft Skills')
    if len(matched_exp) > 2:
        strength_areas.append('Experience')
    if resume.experiences.count() > 0:
        strength_areas.append('Work History')
    if resume.projects.count() > 0:
        strength_areas.append('Projects')
    
    # Generate recommendations
    recommendations = []
    if match_percentage < 50:
        recommendations.append('Consider adding more relevant keywords from the job description')
    if len(missing_keywords) > 10:
        recommendations.append(f'Add {len(missing_keywords)} missing keywords to improve ATS compatibility')
    if not strength_areas:
        recommendations.append('Enhance your resume with more relevant experience and skills')
    if resume.summary and len(resume.summary) < 100:
        recommendations.append('Expand your professional summary to include more keywords')
    
    # Calculate similarity score using SequenceMatcher
    similarity_score = SequenceMatcher(None, resume_text.lower(), job_description.lower()).ratio() * 100
    
    # Combine match percentage with similarity for final score
    final_score = (match_percentage * 0.7 + similarity_score * 0.3)
    
    return {
        'match_percentage': round(final_score, 2),
        'matched_keywords': sorted(list(matched_keywords))[:20],  # Top 20
        'missing_keywords': sorted(list(missing_keywords))[:20],  # Top 20
        'strength_areas': strength_areas if strength_areas else ['General'],
        'recommendations': recommendations if recommendations else ['Resume looks good!'],
        'keyword_match_count': len(matched_keywords),
        'total_job_keywords': len(job_keywords),
        'similarity_score': round(similarity_score, 2),
    }

