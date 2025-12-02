/**
 * Real-time Live Preview System
 * Updates preview as user types
 */

class LivePreview {
    constructor() {
        this.previewContainer = document.getElementById('live-preview');
        this.templateSelector = document.getElementById('template-selector');
        this.currentTemplate = this.templateSelector?.value || 'classic';
        this.updateDebounce = null;
        
        this.init();
    }
    
    init() {
        if (!this.previewContainer) return;
        
        // Listen to all form inputs
        const form = document.getElementById('resumeForm');
        if (form) {
            form.addEventListener('input', () => this.debouncedUpdate());
            form.addEventListener('change', () => this.debouncedUpdate());
        }
        
        // Template selector change
        if (this.templateSelector) {
            this.templateSelector.addEventListener('change', (e) => {
                this.currentTemplate = e.target.value;
                this.updatePreview();
            });
        }
        
        // Initial preview
        this.updatePreview();
    }
    
    debouncedUpdate() {
        clearTimeout(this.updateDebounce);
        this.updateDebounce = setTimeout(() => {
            this.updatePreview();
        }, 300); // 300ms debounce
    }
    
    updatePreview() {
        const data = this.collectFormData();
        const html = this.renderPreview(data);
        this.previewContainer.innerHTML = html;
    }
    
    collectFormData() {
        const form = document.getElementById('resumeForm');
        if (!form) return {};
        
        const formData = new FormData(form);
        const data = {
            full_name: form.querySelector('[name="full_name"]')?.value || '',
            professional_title: form.querySelector('[name="professional_title"]')?.value || '',
            email: form.querySelector('[name="email"]')?.value || '',
            phone: form.querySelector('[name="phone"]')?.value || '',
            address: form.querySelector('[name="address"]')?.value || '',
            linkedin: form.querySelector('[name="linkedin"]')?.value || '',
            github: form.querySelector('[name="github"]')?.value || '',
            portfolio: form.querySelector('[name="portfolio"]')?.value || '',
            summary: form.querySelector('[name="summary"]')?.value || '',
            skills: this.parseSkills(form.querySelector('[name="skills"]')?.value || ''),
            educations: this.collectItems('education'),
            experiences: this.collectItems('experience'),
            projects: this.collectItems('project'),
            certifications: this.collectItems('certification'),
            languages: this.collectItems('language'),
        };
        
        return data;
    }
    
    parseSkills(skillsText) {
        if (!skillsText) return [];
        return skillsText.split(',').map(s => s.trim()).filter(s => s);
    }
    
    collectItems(prefix) {
        const items = [];
        const form = document.getElementById('resumeForm');
        if (!form) return items;
        
        const inputs = form.querySelectorAll(`[name^="${prefix}-"]`);
        const indices = new Set();
        
        inputs.forEach(input => {
            const match = input.name.match(new RegExp(`${prefix}-(\\d+)-`));
            if (match) indices.add(parseInt(match[1]));
        });
        
        indices.forEach(index => {
            const item = {};
            inputs.forEach(input => {
                const match = input.name.match(new RegExp(`${prefix}-${index}-(.+)`));
                if (match) {
                    const field = match[1];
                    if (input.type === 'checkbox') {
                        item[field] = input.checked;
                    } else {
                        item[field] = input.value || '';
                    }
                }
            });
            
            // Only add if has required field
            const requiredFields = {
                education: 'institution',
                experience: 'company',
                project: 'title',
                certification: 'name',
                language: 'name'
            };
            
            if (item[requiredFields[prefix]]) {
                items.push(item);
            }
        });
        
        return items;
    }
    
    renderPreview(data) {
        const template = this.getTemplateHTML(this.currentTemplate, data);
        return template;
    }
    
    getTemplateHTML(templateName, data) {
        // Simple inline template rendering
        // In production, you might want to use a template engine
        
        if (templateName === 'classic') {
            return this.renderClassicTemplate(data);
        } else if (templateName === 'modern') {
            return this.renderModernTemplate(data);
        } else {
            return this.renderProfessionalTemplate(data);
        }
    }
    
    renderClassicTemplate(data) {
        return `
            <div class="resume-preview-classic" style="font-family: 'Inter', sans-serif; padding: 2rem; background: white; max-width: 8.5in; margin: 0 auto;">
                <div style="text-align: center; border-bottom: 3px solid #6366f1; padding-bottom: 1.5rem; margin-bottom: 2rem;">
                    <h1 style="font-size: 2.5rem; margin-bottom: 0.5rem; color: #0f172a;">${data.full_name || 'Your Name'}</h1>
                    ${data.professional_title ? `<p style="font-size: 1.2rem; color: #64748b; margin-bottom: 1rem;">${data.professional_title}</p>` : ''}
                    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 1rem; font-size: 0.9rem; color: #64748b;">
                        ${data.email ? `<span>✉️ ${data.email}</span>` : ''}
                        ${data.phone ? `<span>📞 ${data.phone}</span>` : ''}
                        ${data.linkedin ? `<span>💼 ${data.linkedin}</span>` : ''}
                        ${data.github ? `<span>💻 ${data.github}</span>` : ''}
                    </div>
                </div>
                
                ${data.summary ? `
                <div style="margin-bottom: 2rem;">
                    <h2 style="font-size: 1.2rem; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 0.5rem; margin-bottom: 1rem;">PROFESSIONAL SUMMARY</h2>
                    <p style="line-height: 1.8; color: #475569;">${data.summary.replace(/\n/g, '<br>')}</p>
                </div>
                ` : ''}
                
                ${data.experiences.length > 0 ? `
                <div style="margin-bottom: 2rem;">
                    <h2 style="font-size: 1.2rem; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 0.5rem; margin-bottom: 1rem;">WORK EXPERIENCE</h2>
                    ${data.experiences.map(exp => `
                        <div style="margin-bottom: 1.5rem;">
                            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                                <div>
                                    <strong style="font-size: 1.1rem;">${exp.position || 'Position'}</strong>
                                    <p style="color: #6366f1; margin: 0;">${exp.company || 'Company'}</p>
                                </div>
                                <span style="color: #94a3b8; font-size: 0.9rem;">${this.formatDateRange(exp.start_date, exp.end_date, exp.is_current)}</span>
                            </div>
                            <p style="color: #475569; line-height: 1.8;">${exp.description ? exp.description.replace(/\n/g, '<br>') : ''}</p>
                        </div>
                    `).join('')}
                </div>
                ` : ''}
                
                ${data.educations.length > 0 ? `
                <div style="margin-bottom: 2rem;">
                    <h2 style="font-size: 1.2rem; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 0.5rem; margin-bottom: 1rem;">EDUCATION</h2>
                    ${data.educations.map(edu => `
                        <div style="margin-bottom: 1.5rem;">
                            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                                <div>
                                    <strong style="font-size: 1.1rem;">${edu.degree || 'Degree'}</strong>
                                    <p style="color: #6366f1; margin: 0;">${edu.institution || 'Institution'}</p>
                                </div>
                                <span style="color: #94a3b8; font-size: 0.9rem;">${this.formatDateRange(edu.start_date, edu.end_date, edu.is_current)}</span>
                            </div>
                        </div>
                    `).join('')}
                </div>
                ` : ''}
                
                ${data.skills.length > 0 ? `
                <div style="margin-bottom: 2rem;">
                    <h2 style="font-size: 1.2rem; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 0.5rem; margin-bottom: 1rem;">SKILLS</h2>
                    <div style="display: flex; flex-wrap: wrap; gap: 0.5rem;">
                        ${data.skills.map(skill => `<span style="background: #f1f5f9; padding: 0.5rem 1rem; border-radius: 20px; font-size: 0.9rem;">${skill}</span>`).join('')}
                    </div>
                </div>
                ` : ''}
            </div>
        `;
    }
    
    renderModernTemplate(data) {
        return `
            <div class="resume-preview-modern" style="font-family: 'Inter', sans-serif; background: white; max-width: 8.5in; margin: 0 auto;">
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 3rem 2rem; text-align: center;">
                    <h1 style="font-size: 3rem; margin-bottom: 0.5rem; font-weight: 900;">${data.full_name || 'Your Name'}</h1>
                    ${data.professional_title ? `<p style="font-size: 1.3rem; opacity: 0.95; margin-bottom: 1.5rem;">${data.professional_title}</p>` : ''}
                    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 0.75rem;">
                        ${data.email ? `<span style="background: rgba(255,255,255,0.25); padding: 0.75rem 1.5rem; border-radius: 30px; backdrop-filter: blur(10px);">✉️ ${data.email}</span>` : ''}
                        ${data.phone ? `<span style="background: rgba(255,255,255,0.25); padding: 0.75rem 1.5rem; border-radius: 30px; backdrop-filter: blur(10px);">📞 ${data.phone}</span>` : ''}
                    </div>
                </div>
                <div style="padding: 2rem;">
                    ${data.summary ? `<div style="background: #f8fafc; padding: 2rem; border-radius: 12px; margin-bottom: 2rem; border-left: 5px solid #667eea;"><p style="line-height: 2; color: #4a5568;">${data.summary.replace(/\n/g, '<br>')}</p></div>` : ''}
                    ${data.experiences.length > 0 ? `<div style="margin-bottom: 2rem;"><h2 style="color: #667eea; border-bottom: 4px solid #667eea; padding-bottom: 0.75rem; margin-bottom: 1.5rem;">EXPERIENCE</h2>${data.experiences.map(exp => `<div style="border-left: 5px solid #e2e8f0; padding-left: 2rem; margin-bottom: 2rem;"><strong>${exp.position || 'Position'}</strong> - ${exp.company || 'Company'}<br><small style="color: #a0aec0;">${this.formatDateRange(exp.start_date, exp.end_date, exp.is_current)}</small><p style="margin-top: 0.5rem; color: #4a5568;">${exp.description ? exp.description.replace(/\n/g, '<br>') : ''}</p></div>`).join('')}</div>` : ''}
                    ${data.skills.length > 0 ? `<div style="margin-bottom: 2rem;"><h2 style="color: #667eea; border-bottom: 4px solid #667eea; padding-bottom: 0.75rem; margin-bottom: 1.5rem;">SKILLS</h2><div style="display: flex; flex-wrap: wrap; gap: 0.75rem;">${data.skills.map(skill => `<span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 0.75rem 1.5rem; border-radius: 30px; font-weight: 700;">${skill}</span>`).join('')}</div></div>` : ''}
                </div>
            </div>
        `;
    }
    
    renderProfessionalTemplate(data) {
        return `
            <div class="resume-preview-professional" style="font-family: 'Inter', sans-serif; display: grid; grid-template-columns: 300px 1fr; max-width: 8.5in; margin: 0 auto; background: white;">
                <div style="background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%); color: white; padding: 2.5rem 1.5rem;">
                    <div style="text-align: center; margin-bottom: 2rem; padding-bottom: 2rem; border-bottom: 2px solid rgba(255,255,255,0.25);">
                        <h1 style="font-size: 1.8rem; margin-bottom: 0.75rem; text-transform: uppercase; letter-spacing: 2px;">${data.full_name || 'Your Name'}</h1>
                        ${data.professional_title ? `<p style="font-size: 0.9rem; color: #cbd5e1; text-transform: uppercase; letter-spacing: 2px;">${data.professional_title}</p>` : ''}
                    </div>
                    <div style="margin-bottom: 2rem;">
                        <h3 style="font-size: 0.9rem; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 1rem; border-bottom: 2px solid rgba(255,255,255,0.25); padding-bottom: 0.75rem;">CONTACT</h3>
                        ${data.email ? `<div style="background: rgba(255,255,255,0.08); padding: 1rem; border-left: 3px solid #6366f1; margin-bottom: 1rem; border-radius: 6px;"><small style="color: #e2e8f0;">✉️ ${data.email}</small></div>` : ''}
                        ${data.phone ? `<div style="background: rgba(255,255,255,0.08); padding: 1rem; border-left: 3px solid #6366f1; margin-bottom: 1rem; border-radius: 6px;"><small style="color: #e2e8f0;">📞 ${data.phone}</small></div>` : ''}
                    </div>
                    ${data.skills.length > 0 ? `<div><h3 style="font-size: 0.9rem; text-transform: uppercase; letter-spacing: 2px; margin-bottom: 1rem; border-bottom: 2px solid rgba(255,255,255,0.25); padding-bottom: 0.75rem;">SKILLS</h3>${data.skills.map(skill => `<div style="padding: 0.75rem 0; border-bottom: 1px solid rgba(255,255,255,0.15); color: #e2e8f0; font-size: 0.9rem;">${skill}</div>`).join('')}</div>` : ''}
                </div>
                <div style="padding: 2.5rem;">
                    ${data.summary ? `<div style="margin-bottom: 2rem;"><h2 style="font-size: 1.3rem; color: #0f172a; border-bottom: 4px solid #6366f1; padding-bottom: 0.75rem; margin-bottom: 1rem; text-transform: uppercase;">PROFESSIONAL SUMMARY</h2><p style="line-height: 1.9; color: #475569;">${data.summary.replace(/\n/g, '<br>')}</p></div>` : ''}
                    ${data.experiences.length > 0 ? `<div style="margin-bottom: 2rem;"><h2 style="font-size: 1.3rem; color: #0f172a; border-bottom: 4px solid #6366f1; padding-bottom: 0.75rem; margin-bottom: 1rem; text-transform: uppercase;">EXPERIENCE</h2>${data.experiences.map(exp => `<div style="position: relative; padding-left: 1.5rem; margin-bottom: 2rem;"><div style="position: absolute; left: 0; top: 0.5rem; width: 10px; height: 10px; background: #6366f1; border-radius: 50%;"></div><strong>${exp.position || 'Position'}</strong> - ${exp.company || 'Company'}<br><small style="color: #94a3b8;">${this.formatDateRange(exp.start_date, exp.end_date, exp.is_current)}</small><p style="margin-top: 0.75rem; color: #475569; line-height: 1.85;">${exp.description ? exp.description.replace(/\n/g, '<br>') : ''}</p></div>`).join('')}</div>` : ''}
                </div>
            </div>
        `;
    }
    
    formatDateRange(start, end, isCurrent) {
        if (!start && !end) return '';
        const startStr = start ? new Date(start).toLocaleDateString('en-US', { month: 'short', year: 'numeric' }) : '';
        const endStr = isCurrent ? 'Present' : (end ? new Date(end).toLocaleDateString('en-US', { month: 'short', year: 'numeric' }) : '');
        return startStr && endStr ? `${startStr} - ${endStr}` : startStr || endStr;
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new LivePreview();
});

