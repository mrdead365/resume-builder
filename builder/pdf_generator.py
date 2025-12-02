"""
PDF Generation using ReportLab - Professional, dependency-free PDF creation.
"""
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
from django.utils.html import strip_tags
from reportlab.platypus.flowables import HRFlowable


def format_text(text):
    """Convert HTML-like text to plain text for ReportLab."""
    if not text:
        return ""
    # Remove HTML tags and convert line breaks
    text = strip_tags(str(text))
    text = text.replace('\n', '<br/>')
    return text


def create_resume_pdf(resume):
    """
    Generate PDF resume using ReportLab (Classic and Modern templates).
    Returns BytesIO buffer with PDF content.
    """
    buffer = BytesIO()
    
    # Create PDF document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=12,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=colors.HexColor('#64748b'),
        spaceAfter=20,
        alignment=TA_CENTER
    )
    
    section_title_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#0f172a'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    normal_style = ParagraphStyle(
        'NormalText',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#475569'),
        alignment=TA_JUSTIFY,
        leading=14
    )
    
    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#64748b'),
        alignment=TA_CENTER,
        spaceAfter=20
    )
    
    # Header
    story.append(Paragraph(resume.full_name or "Your Name", title_style))
    if resume.professional_title:
        story.append(Paragraph(resume.professional_title, subtitle_style))
    
    # Contact Information
    contact_items = []
    if resume.email:
        contact_items.append(f"✉️ {resume.email}")
    if resume.phone:
        contact_items.append(f"📞 {resume.phone}")
    if resume.linkedin:
        contact_items.append(f"💼 {resume.linkedin}")
    if resume.github:
        contact_items.append(f"💻 {resume.github}")
    if resume.address:
        contact_items.append(f"📍 {resume.address}")
    
    if contact_items:
        contact_text = " | ".join(contact_items)
        story.append(Paragraph(contact_text, contact_style))
    
    # Divider line
    story.append(Spacer(1, 0.1*inch))
    divider = Table([['']], colWidths=[7*inch], rowHeights=[2])
    divider.setStyle(TableStyle([
        ('LINEBELOW', (0, 0), (-1, -1), 2, colors.HexColor('#6366f1')),
    ]))
    story.append(divider)
    story.append(Spacer(1, 0.2*inch))
    
    # Professional Summary
    if resume.summary:
        story.append(Paragraph("PROFESSIONAL SUMMARY", section_title_style))
        summary_text = format_text(resume.summary)
        story.append(Paragraph(summary_text, normal_style))
        story.append(Spacer(1, 0.15*inch))
    
    # Work Experience
    if resume.experiences.all():
        story.append(Paragraph("WORK EXPERIENCE", section_title_style))
        for exp in resume.experiences.all():
            # Position and Company
            exp_header = f"<b>{exp.position or 'Position'}</b> - {exp.company or 'Company'}"
            story.append(Paragraph(exp_header, ParagraphStyle(
                'ExpHeader',
                parent=styles['Normal'],
                fontSize=11,
                textColor=colors.HexColor('#0f172a'),
                fontName='Helvetica-Bold',
                spaceAfter=4
            )))
            
            # Date range
            date_str = ""
            if exp.start_date:
                date_str = exp.start_date.strftime("%b %Y")
            if exp.end_date:
                date_str += f" - {exp.end_date.strftime('%b %Y')}"
            elif exp.is_current:
                date_str += " - Present"
            
            if date_str:
                story.append(Paragraph(date_str, ParagraphStyle(
                    'Date',
                    parent=styles['Normal'],
                    fontSize=9,
                    textColor=colors.HexColor('#94a3b8'),
                    spaceAfter=8
                )))
            
            # Description
            if exp.description:
                desc_text = format_text(exp.description)
                story.append(Paragraph(desc_text, normal_style))
            
            story.append(Spacer(1, 0.15*inch))
    
    # Education
    if resume.educations.all():
        story.append(Paragraph("EDUCATION", section_title_style))
        for edu in resume.educations.all():
            edu_header = f"<b>{edu.degree or 'Degree'}</b>"
            if edu.field_of_study:
                edu_header += f" - {edu.field_of_study}"
            edu_header += f" - {edu.institution or 'Institution'}"
            story.append(Paragraph(edu_header, ParagraphStyle(
                'EduHeader',
                parent=styles['Normal'],
                fontSize=11,
                textColor=colors.HexColor('#0f172a'),
                fontName='Helvetica-Bold',
                spaceAfter=4
            )))
            
            # Date range
            date_str = ""
            if edu.start_date:
                date_str = edu.start_date.strftime("%b %Y")
            if edu.end_date:
                date_str += f" - {edu.end_date.strftime('%b %Y')}"
            elif edu.is_current:
                date_str += " - Present"
            
            if date_str:
                story.append(Paragraph(date_str, ParagraphStyle(
                    'Date',
                    parent=styles['Normal'],
                    fontSize=9,
                    textColor=colors.HexColor('#94a3b8'),
                    spaceAfter=8
                )))
            
            if edu.description:
                desc_text = format_text(edu.description)
                story.append(Paragraph(desc_text, normal_style))
            
            story.append(Spacer(1, 0.15*inch))
    
    # Skills
    if resume.resume_skills.all():
        story.append(Paragraph("TECHNICAL SKILLS", section_title_style))
        skills_list = [rs.skill.name for rs in resume.resume_skills.all()]
        skills_text = " • ".join(skills_list)
        story.append(Paragraph(skills_text, normal_style))
        story.append(Spacer(1, 0.15*inch))
    
    # Projects
    if resume.projects.all():
        story.append(Paragraph("PROJECTS", section_title_style))
        for proj in resume.projects.all():
            proj_header = f"<b>{proj.title or 'Project Title'}</b>"
            if proj.link:
                proj_header += f" - {proj.link}"
            story.append(Paragraph(proj_header, ParagraphStyle(
                'ProjHeader',
                parent=styles['Normal'],
                fontSize=11,
                textColor=colors.HexColor('#0f172a'),
                fontName='Helvetica-Bold',
                spaceAfter=4
            )))
            
            if proj.description:
                desc_text = format_text(proj.description)
                story.append(Paragraph(desc_text, normal_style))
            
            if proj.technologies:
                tech_text = f"<i>Technologies: {proj.technologies}</i>"
                story.append(Paragraph(tech_text, ParagraphStyle(
                    'Tech',
                    parent=styles['Normal'],
                    fontSize=9,
                    textColor=colors.HexColor('#94a3b8'),
                    spaceAfter=8
                )))
            
            story.append(Spacer(1, 0.15*inch))
    
    # Certifications (compact)
    if resume.certifications.all():
        story.append(Paragraph("CERTIFICATIONS", section_title_style))
        cert_texts = []
        for cert in resume.certifications.all():
            cert_info = f"<b>{cert.name}</b>"
            if cert.issuer:
                cert_info += f" - {cert.issuer}"
            if cert.issue_date:
                cert_info += f" ({cert.issue_date.strftime('%b %Y')})"
            cert_texts.append(cert_info)
        
        # Display certifications in a compact format
        cert_paragraph = Paragraph(" • ".join(cert_texts), normal_style)
        story.append(cert_paragraph)
        story.append(Spacer(1, 0.15*inch))
    
    # Languages
    if resume.languages.all():
        story.append(Paragraph("LANGUAGES", section_title_style))
        lang_list = []
        for lang in resume.languages.all():
            lang_list.append(f"<b>{lang.name}</b> - {lang.get_proficiency_display()}")
        lang_text = " • ".join(lang_list)
        story.append(Paragraph(lang_text, normal_style))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer


def create_professional_resume_pdf(resume):
    """
    Generate Professional template PDF with two-column layout using ReportLab.
    """
    buffer = BytesIO()
    
    # Create PDF document
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch
    )
    
    story = []
    styles = getSampleStyleSheet()
    
    # Define column widths
    sidebar_width = 2.5*inch
    main_width = 5.5*inch
    
    # Sidebar styles
    sidebar_title_style = ParagraphStyle(
        'SidebarTitle',
        parent=styles['Normal'],
        fontSize=16,
        textColor=colors.white,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        spaceAfter=8
    )
    
    sidebar_subtitle_style = ParagraphStyle(
        'SidebarSubtitle',
        parent=styles['Normal'],
        fontSize=9,
        textColor=colors.HexColor('#CBD5E1'),
        alignment=TA_CENTER,
        spaceAfter=20
    )
    
    sidebar_section_style = ParagraphStyle(
        'SidebarSection',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.white,
        fontName='Helvetica-Bold',
        spaceAfter=8,
        spaceBefore=15
    )
    
    sidebar_text_style = ParagraphStyle(
        'SidebarText',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.HexColor('#E2E8F0'),
        spaceAfter=6,
        leftIndent=0
    )
    
    # Main content styles
    main_section_style = ParagraphStyle(
        'MainSection',
        parent=styles['Heading2'],
        fontSize=12,
        textColor=colors.HexColor('#0F172A'),
        fontName='Helvetica-Bold',
        spaceAfter=10,
        spaceBefore=20
    )
    
    main_text_style = ParagraphStyle(
        'MainText',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.HexColor('#475569'),
        leading=14,
        spaceAfter=8
    )
    
    # Build sidebar content
    sidebar_elements = []
    sidebar_elements.append(Paragraph(resume.full_name or "Your Name", sidebar_title_style))
    if resume.professional_title:
        sidebar_elements.append(Paragraph(resume.professional_title.upper(), sidebar_subtitle_style))
    sidebar_elements.append(Spacer(1, 0.2*inch))
    
    # Sidebar: Contact
    sidebar_elements.append(Paragraph("CONTACT", sidebar_section_style))
    if resume.email:
        sidebar_elements.append(Paragraph(f"✉️ {resume.email}", sidebar_text_style))
    if resume.phone:
        sidebar_elements.append(Paragraph(f"📞 {resume.phone}", sidebar_text_style))
    if resume.address:
        sidebar_elements.append(Paragraph(f"📍 {format_text(resume.address)}", sidebar_text_style))
    sidebar_elements.append(Spacer(1, 0.15*inch))
    
    # Sidebar: Skills
    if resume.resume_skills.all():
        sidebar_elements.append(Paragraph("SKILLS", sidebar_section_style))
        for rs in resume.resume_skills.all():
            sidebar_elements.append(Paragraph(rs.skill.name, sidebar_text_style))
        sidebar_elements.append(Spacer(1, 0.15*inch))
    
    # Sidebar: Languages
    if resume.languages.all():
        sidebar_elements.append(Paragraph("LANGUAGES", sidebar_section_style))
        for lang in resume.languages.all():
            sidebar_elements.append(Paragraph(
                f"{lang.name} - {lang.get_proficiency_display()}",
                sidebar_text_style
            ))
        sidebar_elements.append(Spacer(1, 0.15*inch))
    
    # Sidebar: Certifications
    if resume.certifications.all():
        sidebar_elements.append(Paragraph("CERTIFICATIONS", sidebar_section_style))
        for cert in resume.certifications.all():
            cert_text = cert.name
            if cert.issuer:
                cert_text += f" - {cert.issuer}"
            sidebar_elements.append(Paragraph(cert_text, sidebar_text_style))
    
    # Build main content
    main_elements = []
    
    # Main: Summary
    if resume.summary:
        main_elements.append(Paragraph("PROFESSIONAL SUMMARY", main_section_style))
        main_elements.append(Paragraph(format_text(resume.summary), main_text_style))
        main_elements.append(Spacer(1, 0.15*inch))
    
    # Main: Experience
    if resume.experiences.all():
        main_elements.append(Paragraph("PROFESSIONAL EXPERIENCE", main_section_style))
        for exp in resume.experiences.all():
            exp_header = f"<b>{exp.position or 'Position'}</b> - {exp.company or 'Company'}"
            main_elements.append(Paragraph(exp_header, ParagraphStyle(
                'ExpHeader',
                parent=styles['Normal'],
                fontSize=11,
                fontName='Helvetica-Bold',
                spaceAfter=4
            )))
            
            date_str = ""
            if exp.start_date:
                date_str = exp.start_date.strftime("%b %Y")
            if exp.end_date:
                date_str += f" - {exp.end_date.strftime('%b %Y')}"
            elif exp.is_current:
                date_str += " - Present"
            
            if date_str:
                main_elements.append(Paragraph(date_str, ParagraphStyle(
                    'Date',
                    parent=styles['Normal'],
                    fontSize=9,
                    textColor=colors.HexColor('#94a3b8'),
                    spaceAfter=6
                )))
            
            if exp.description:
                main_elements.append(Paragraph(format_text(exp.description), main_text_style))
            main_elements.append(Spacer(1, 0.12*inch))
    
    # Main: Education
    if resume.educations.all():
        main_elements.append(Paragraph("EDUCATION", main_section_style))
        for edu in resume.educations.all():
            edu_header = f"<b>{edu.degree or 'Degree'}</b>"
            if edu.field_of_study:
                edu_header += f" - {edu.field_of_study}"
            edu_header += f" - {edu.institution or 'Institution'}"
            main_elements.append(Paragraph(edu_header, ParagraphStyle(
                'EduHeader',
                parent=styles['Normal'],
                fontSize=11,
                fontName='Helvetica-Bold',
                spaceAfter=4
            )))
            
            date_str = ""
            if edu.start_date:
                date_str = edu.start_date.strftime("%b %Y")
            if edu.end_date:
                date_str += f" - {edu.end_date.strftime('%b %Y')}"
            elif edu.is_current:
                date_str += " - Present"
            
            if date_str:
                main_elements.append(Paragraph(date_str, ParagraphStyle(
                    'Date',
                    parent=styles['Normal'],
                    fontSize=9,
                    textColor=colors.HexColor('#94a3b8'),
                    spaceAfter=6
                )))
            
            if edu.description:
                main_elements.append(Paragraph(format_text(edu.description), main_text_style))
            main_elements.append(Spacer(1, 0.12*inch))
    
    # Main: Projects
    if resume.projects.all():
        main_elements.append(Paragraph("PROJECTS", main_section_style))
        for proj in resume.projects.all():
            proj_header = f"<b>{proj.title or 'Project Title'}</b>"
            if proj.link:
                proj_header += f" - {proj.link}"
            main_elements.append(Paragraph(proj_header, ParagraphStyle(
                'ProjHeader',
                parent=styles['Normal'],
                fontSize=11,
                fontName='Helvetica-Bold',
                spaceAfter=4
            )))
            
            if proj.description:
                main_elements.append(Paragraph(format_text(proj.description), main_text_style))
            
            if proj.technologies:
                main_elements.append(Paragraph(
                    f"<i>Technologies: {proj.technologies}</i>",
                    ParagraphStyle(
                        'Tech',
                        parent=styles['Normal'],
                        fontSize=9,
                        textColor=colors.HexColor('#94a3b8'),
                        spaceAfter=6
                    )
                ))
            main_elements.append(Spacer(1, 0.12*inch))
    
    # Create sidebar table with dark background
    sidebar_table = Table([[elem] for elem in sidebar_elements], colWidths=[sidebar_width])
    sidebar_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#1E293B')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 15),
        ('RIGHTPADDING', (0, 0), (-1, -1), 15),
        ('TOPPADDING', (0, 0), (-1, -1), 20),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))
    
    # Create main content table
    main_table = Table([[elem] for elem in main_elements], colWidths=[main_width])
    main_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 20),
        ('RIGHTPADDING', (0, 0), (-1, -1), 20),
        ('TOPPADDING', (0, 0), (-1, -1), 20),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))
    
    # Combine into two-column layout
    two_col_table = Table(
        [[sidebar_table, main_table]],
        colWidths=[sidebar_width, main_width]
    )
    two_col_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    story.append(two_col_table)
    doc.build(story)
    buffer.seek(0)
    return buffer
