// JavaScript for dynamic form fields in resume form

document.addEventListener('DOMContentLoaded', function() {
    let educationCount = parseInt(document.getElementById('education-count')?.value || '0');
    let experienceCount = parseInt(document.getElementById('experience-count')?.value || '0');
    let projectCount = parseInt(document.getElementById('project-count')?.value || '0');
    let certificationCount = parseInt(document.getElementById('certification-count')?.value || '0');
    let languageCount = parseInt(document.getElementById('language-count')?.value || '0');

    // Education Section
    const addEducationBtn = document.getElementById('add-education');
    const educationContainer = document.getElementById('education-container');
    const educationCountInput = document.getElementById('education-count');

    if (addEducationBtn) {
        addEducationBtn.addEventListener('click', function() {
            const index = educationCount;
            const educationHtml = `
                <div class="dynamic-form-section education-item">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Institution *</label>
                            <input type="text" name="education-${index}-institution" class="form-control" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Degree</label>
                            <input type="text" name="education-${index}-degree" class="form-control">
                        </div>
                    </div>
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Field of Study</label>
                            <input type="text" name="education-${index}-field_of_study" class="form-control">
                        </div>
                        <div class="col-md-3 mb-3">
                            <label class="form-label">Start Date</label>
                            <input type="date" name="education-${index}-start_date" class="form-control">
                        </div>
                        <div class="col-md-3 mb-3">
                            <label class="form-label">End Date</label>
                            <input type="date" name="education-${index}-end_date" class="form-control">
                        </div>
                    </div>
                    <div class="mb-3">
                        <div class="form-check">
                            <input type="checkbox" name="education-${index}-is_current" class="form-check-input">
                            <label class="form-check-label">Currently studying</label>
                        </div>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Description</label>
                        <textarea name="education-${index}-description" class="form-control" rows="3"></textarea>
                    </div>
                    <button type="button" class="btn btn-sm btn-danger remove-btn remove-education">
                        <i class="bi bi-trash"></i> Remove
                    </button>
                </div>
            `;
            educationContainer.insertAdjacentHTML('beforeend', educationHtml);
            educationCount++;
            educationCountInput.value = educationCount;
        });
    }

    // Remove Education
    document.addEventListener('click', function(e) {
        if (e.target.closest('.remove-education')) {
            e.target.closest('.education-item').remove();
            educationCount--;
            educationCountInput.value = educationCount;
        }
    });

    // Experience Section
    const addExperienceBtn = document.getElementById('add-experience');
    const experienceContainer = document.getElementById('experience-container');
    const experienceCountInput = document.getElementById('experience-count');

    if (addExperienceBtn) {
        addExperienceBtn.addEventListener('click', function() {
            const index = experienceCount;
            const experienceHtml = `
                <div class="dynamic-form-section experience-item">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Company *</label>
                            <input type="text" name="experience-${index}-company" class="form-control" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Position</label>
                            <input type="text" name="experience-${index}-position" class="form-control">
                        </div>
                    </div>
                    <div class="row">
                        <div class="col-md-4 mb-3">
                            <label class="form-label">Start Date</label>
                            <input type="date" name="experience-${index}-start_date" class="form-control">
                        </div>
                        <div class="col-md-4 mb-3">
                            <label class="form-label">End Date</label>
                            <input type="date" name="experience-${index}-end_date" class="form-control">
                        </div>
                        <div class="col-md-4 mb-3">
                            <div class="form-check mt-4">
                                <input type="checkbox" name="experience-${index}-is_current" class="form-check-input">
                                <label class="form-check-label">Current Job</label>
                            </div>
                        </div>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Description *</label>
                        <textarea name="experience-${index}-description" class="form-control" rows="4" required></textarea>
                    </div>
                    <button type="button" class="btn btn-sm btn-danger remove-btn remove-experience">
                        <i class="bi bi-trash"></i> Remove
                    </button>
                </div>
            `;
            experienceContainer.insertAdjacentHTML('beforeend', experienceHtml);
            experienceCount++;
            experienceCountInput.value = experienceCount;
        });
    }

    // Remove Experience
    document.addEventListener('click', function(e) {
        if (e.target.closest('.remove-experience')) {
            e.target.closest('.experience-item').remove();
            experienceCount--;
            experienceCountInput.value = experienceCount;
        }
    });

    // Project Section
    const addProjectBtn = document.getElementById('add-project');
    const projectContainer = document.getElementById('project-container');
    const projectCountInput = document.getElementById('project-count');

    if (addProjectBtn) {
        addProjectBtn.addEventListener('click', function() {
            const index = projectCount;
            const projectHtml = `
                <div class="dynamic-form-section project-item">
                    <div class="mb-3">
                        <label class="form-label">Title *</label>
                        <input type="text" name="project-${index}-title" class="form-control" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Description *</label>
                        <textarea name="project-${index}-description" class="form-control" rows="3" required></textarea>
                    </div>
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Link</label>
                            <input type="url" name="project-${index}-link" class="form-control">
                        </div>
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Technologies</label>
                            <input type="text" name="project-${index}-technologies" class="form-control" placeholder="Comma-separated">
                        </div>
                    </div>
                    <button type="button" class="btn btn-sm btn-danger remove-btn remove-project">
                        <i class="bi bi-trash"></i> Remove
                    </button>
                </div>
            `;
            projectContainer.insertAdjacentHTML('beforeend', projectHtml);
            projectCount++;
            projectCountInput.value = projectCount;
        });
    }

    // Remove Project
    document.addEventListener('click', function(e) {
        if (e.target.closest('.remove-project')) {
            e.target.closest('.project-item').remove();
            projectCount--;
            projectCountInput.value = projectCount;
        }
    });

    // Certification Section
    const addCertificationBtn = document.getElementById('add-certification');
    const certificationContainer = document.getElementById('certification-container');
    const certificationCountInput = document.getElementById('certification-count');

    if (addCertificationBtn) {
        addCertificationBtn.addEventListener('click', function() {
            const index = certificationCount;
            const certificationHtml = `
                <div class="dynamic-form-section certification-item">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Name *</label>
                            <input type="text" name="certification-${index}-name" class="form-control" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Issuer</label>
                            <input type="text" name="certification-${index}-issuer" class="form-control">
                        </div>
                    </div>
                    <div class="row">
                        <div class="col-md-4 mb-3">
                            <label class="form-label">Issue Date</label>
                            <input type="date" name="certification-${index}-issue_date" class="form-control">
                        </div>
                        <div class="col-md-4 mb-3">
                            <label class="form-label">Expiry Date</label>
                            <input type="date" name="certification-${index}-expiry_date" class="form-control">
                        </div>
                        <div class="col-md-4 mb-3">
                            <label class="form-label">Credential ID</label>
                            <input type="text" name="certification-${index}-credential_id" class="form-control">
                        </div>
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Credential URL</label>
                        <input type="url" name="certification-${index}-credential_url" class="form-control">
                    </div>
                    <button type="button" class="btn btn-sm btn-danger remove-btn remove-certification">
                        <i class="bi bi-trash"></i> Remove
                    </button>
                </div>
            `;
            certificationContainer.insertAdjacentHTML('beforeend', certificationHtml);
            certificationCount++;
            certificationCountInput.value = certificationCount;
        });
    }

    // Remove Certification
    document.addEventListener('click', function(e) {
        if (e.target.closest('.remove-certification')) {
            e.target.closest('.certification-item').remove();
            certificationCount--;
            certificationCountInput.value = certificationCount;
        }
    });

    // Language Section
    const addLanguageBtn = document.getElementById('add-language');
    const languageContainer = document.getElementById('language-container');
    const languageCountInput = document.getElementById('language-count');

    if (addLanguageBtn) {
        addLanguageBtn.addEventListener('click', function() {
            const index = languageCount;
            const languageHtml = `
                <div class="dynamic-form-section language-item">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Language *</label>
                            <input type="text" name="language-${index}-name" class="form-control" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label class="form-label">Proficiency</label>
                            <select name="language-${index}-proficiency" class="form-select">
                                <option value="native">Native</option>
                                <option value="fluent">Fluent</option>
                                <option value="intermediate" selected>Intermediate</option>
                                <option value="basic">Basic</option>
                            </select>
                        </div>
                    </div>
                    <button type="button" class="btn btn-sm btn-danger remove-btn remove-language">
                        <i class="bi bi-trash"></i> Remove
                    </button>
                </div>
            `;
            languageContainer.insertAdjacentHTML('beforeend', languageHtml);
            languageCount++;
            languageCountInput.value = languageCount;
        });
    }

    // Remove Language
    document.addEventListener('click', function(e) {
        if (e.target.closest('.remove-language')) {
            e.target.closest('.language-item').remove();
            languageCount--;
            languageCountInput.value = languageCount;
        }
    });

    // Update form counts before submission
    const resumeForm = document.getElementById('resumeForm');
    if (resumeForm) {
        resumeForm.addEventListener('submit', function(e) {
            // Update all form counts before submission
            const educationItems = document.querySelectorAll('.education-item').length;
            const experienceItems = document.querySelectorAll('.experience-item').length;
            const projectItems = document.querySelectorAll('.project-item').length;
            const certificationItems = document.querySelectorAll('.certification-item').length;
            const languageItems = document.querySelectorAll('.language-item').length;
            
            document.getElementById('education-count').value = educationItems;
            document.getElementById('experience-count').value = experienceItems;
            document.getElementById('project-count').value = projectItems;
            document.getElementById('certification-count').value = certificationItems;
            document.getElementById('language-count').value = languageItems;
            
            // Show loading state
            const submitBtn = document.getElementById('saveResumeBtn');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Saving...';
            }
        });
    }
});

