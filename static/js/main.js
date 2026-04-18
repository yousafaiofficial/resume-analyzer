/* ═══════════════════════════════════════════
   RESUMEAI — Main JavaScript
   ═══════════════════════════════════════════ */

'use strict';

// ── State ──────────────────────────────────
let currentMode = 'title';
let lastResult  = null;

// ── Init ───────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
    initParticles();
    initScrollNav();
    initUploadZone();
    initTextarea();
});

// ═══════════════════════════════════════════
// PARTICLE SYSTEM
// ═══════════════════════════════════════════
function initParticles() {
    const canvas = document.getElementById('particleCanvas');
    const ctx    = canvas.getContext('2d');
    let particles = [];
    let W, H;

    function resize() {
        W = canvas.width  = window.innerWidth;
        H = canvas.height = window.innerHeight;
    }
    resize();
    window.addEventListener('resize', resize);

    function Particle() {
        this.reset = function() {
            this.x    = Math.random() * W;
            this.y    = Math.random() * H;
            this.size = Math.random() * 1.5 + 0.3;
            this.vx   = (Math.random() - 0.5) * 0.3;
            this.vy   = -Math.random() * 0.4 - 0.1;
            this.life = 0;
            this.maxLife = Math.random() * 300 + 200;
            const colors = ['167,139,250', '56,189,248', '52,211,153'];
            this.color = colors[Math.floor(Math.random() * colors.length)];
        };
        this.reset();
        this.life = Math.random() * this.maxLife;
    }

    for (let i = 0; i < 80; i++) particles.push(new Particle());

    function draw() {
        ctx.clearRect(0, 0, W, H);
        particles.forEach(p => {
            p.x += p.vx;
            p.y += p.vy;
            p.life++;
            if (p.life > p.maxLife || p.y < -10) p.reset();

            const alpha = Math.sin((p.life / p.maxLife) * Math.PI) * 0.6;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(${p.color}, ${alpha})`;
            ctx.fill();
        });
        requestAnimationFrame(draw);
    }
    draw();
}

// ═══════════════════════════════════════════
// SCROLL NAVBAR
// ═══════════════════════════════════════════
function initScrollNav() {
    const nav = document.getElementById('navbar');
    window.addEventListener('scroll', () => {
        nav.classList.toggle('scrolled', window.scrollY > 40);
    }, { passive: true });
}

// ═══════════════════════════════════════════
// UPLOAD ZONE
// ═══════════════════════════════════════════
function initUploadZone() {
    const zone    = document.getElementById('uploadZone');
    const input   = document.getElementById('resumeFile');

    zone.addEventListener('dragover', e => {
        e.preventDefault();
        zone.classList.add('dragover');
    });
    zone.addEventListener('dragleave', () => zone.classList.remove('dragover'));
    zone.addEventListener('drop', e => {
        e.preventDefault();
        zone.classList.remove('dragover');
        const file = e.dataTransfer.files[0];
        if (file && file.type === 'application/pdf') {
            setFileInput(file);
        } else {
            showToast('Please drop a PDF file.', 'error');
        }
    });

    input.addEventListener('change', () => {
        if (input.files[0]) setFileInput(input.files[0]);
    });
}

function setFileInput(file) {
    const zone         = document.getElementById('uploadZone');
    const idle         = document.getElementById('uploadIdle');
    const success      = document.getElementById('uploadSuccess');
    const filename     = document.getElementById('uploadFilename');
    const progressBar  = document.getElementById('uploadProgressBar');
    const progressFill = document.getElementById('uploadProgressFill');

    // Show progress animation
    progressBar.classList.remove('hidden');
    let progress = 0;
    const interval = setInterval(() => {
        progress = Math.min(progress + Math.random() * 25, 95);
        progressFill.style.width = progress + '%';
    }, 80);

    setTimeout(() => {
        clearInterval(interval);
        progressFill.style.width = '100%';
        setTimeout(() => {
            progressBar.classList.add('hidden');
            progressFill.style.width = '0%';
            idle.classList.add('hidden');
            success.classList.remove('hidden');
            zone.classList.add('has-file');
            filename.textContent = file.name;
            updateStatus('File ready', true);
        }, 200);
    }, 700);
}

function clearFile(e) {
    e.stopPropagation();
    const zone    = document.getElementById('uploadZone');
    const idle    = document.getElementById('uploadIdle');
    const success = document.getElementById('uploadSuccess');
    const input   = document.getElementById('resumeFile');

    input.value = '';
    zone.classList.remove('has-file');
    idle.classList.remove('hidden');
    success.classList.add('hidden');
    updateStatus('Ready', false);
}

// ═══════════════════════════════════════════
// TEXTAREA
// ═══════════════════════════════════════════
function initTextarea() {
    const ta = document.getElementById('jobInput');
    ta.addEventListener('input', () => handleTextareaInput(ta));
}

function handleTextareaInput(el) {
    const count = el.value.length;
    document.getElementById('charCount').textContent =
        count === 0 ? '0 characters' : `${count.toLocaleString()} character${count !== 1 ? 's' : ''}`;
}

function fillQuick(title) {
    const ta = document.getElementById('jobInput');
    ta.value = title;
    handleTextareaInput(ta);

    // Ensure title mode is active
    if (currentMode !== 'title') setMode('title');

    // Pulse the textarea
    ta.style.borderColor = 'rgba(167,139,250,0.6)';
    setTimeout(() => { ta.style.borderColor = ''; }, 800);
}

// ═══════════════════════════════════════════
// MODE TOGGLE
// ═══════════════════════════════════════════
function setMode(mode) {
    currentMode = mode;
    document.getElementById('optTitle').classList.toggle('active', mode === 'title');
    document.getElementById('optDesc').classList.toggle('active', mode === 'description');

    const ta = document.getElementById('jobInput');
    ta.placeholder = mode === 'title'
        ? 'e.g. Data Scientist, Machine Learning Engineer, Backend Developer...'
        : 'Paste the complete job description here...';

    // Show/hide quick titles
    const quick = document.querySelector('.quick-titles');
    quick.style.opacity = mode === 'title' ? '1' : '0.3';
}

// ═══════════════════════════════════════════
// STATUS
// ═══════════════════════════════════════════
function updateStatus(text, active) {
    const dot  = document.querySelector('.status-dot');
    const label = document.querySelector('.status-text');
    if (label) label.textContent = text;
    if (dot) dot.style.background = active ? 'var(--purple)' : 'var(--green)';
}

// ═══════════════════════════════════════════
// ANALYZE
// ═══════════════════════════════════════════
async function analyzeResume() {
    const fileInput = document.getElementById('resumeFile');
    const jobInput  = document.getElementById('jobInput').value.trim();

    hideError();

    // Validate
    if (!fileInput.files[0]) { showError('Please upload a PDF resume first.'); return; }
    if (!jobInput)           { showError('Please enter a job title or description.'); return; }

    // Build payload
    const formData = new FormData();
    formData.append('resume',      fileInput.files[0]);
    formData.append('job_input',   jobInput);
    formData.append('input_type',  currentMode);

    setLoading(true);
    updateStatus('Analyzing...', true);

    try {
        const response = await fetch('/analyze', { method: 'POST', body: formData });
        const result   = await response.json();

        if (!response.ok || result.error) {
            showError(result.error || 'Analysis failed. Please try again.');
            return;
        }

        lastResult = result.data;
        displayResults(result.data);

    } catch (err) {
        showError('Could not connect to server. Is the Flask app running?');
    } finally {
        setLoading(false);
        updateStatus('Ready', false);
    }
}

// ═══════════════════════════════════════════
// DISPLAY RESULTS
// ═══════════════════════════════════════════
function displayResults(data) {
    const resultsPanel = document.getElementById('resultsPanel');

    // Show results panel
    resultsPanel.classList.remove('hidden');

    // Animate score
    animateScore(data.match_score);

    // Verdict
    const verdict = getVerdict(data.match_score);
    document.getElementById('scoreVerdict').textContent = verdict.title;
    document.getElementById('scoreDesc').textContent    = verdict.desc;

    // Metrics
    animateBar('semanticBar', data.semantic_score);
    animateBar('skillBar',    data.skill_score);
    setTimeout(() => {
        document.getElementById('semanticVal').textContent = data.semantic_score + '%';
        document.getElementById('skillVal').textContent    = data.skill_score    + '%';
    }, 400);

    // Skills
    renderSkills('pane-matched', data.matched_skills, 'matched');
    renderSkills('pane-missing', data.missing_skills, 'missing');
    renderSkills('pane-all',     data.resume_skills,  'all');

    // Badges
    document.getElementById('badge-matched').textContent = data.matched_skills.length;
    document.getElementById('badge-missing').textContent = data.missing_skills.length;
    document.getElementById('badge-all').textContent     = data.resume_skills.length;

    // Recommendation
    showRecommendation(data);

    // Scroll to results smoothly
    setTimeout(() => {
        resultsPanel.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 200);
}

// ═══════════════════════════════════════════
// SCORE ANIMATION
// ═══════════════════════════════════════════
function animateScore(score) {
    const ring     = document.getElementById('scoreRing');
    const ringGlow = document.getElementById('scoreRingGlow');
    const display  = document.getElementById('scoreDisplay');
    const circumference = 415;

    // Set gradient colors based on score
    const gradStop1 = document.getElementById('gradStop1');
    const gradStop2 = document.getElementById('gradStop2');
    if (score >= 70) {
        gradStop1.setAttribute('stop-color', '#34d399');
        gradStop2.setAttribute('stop-color', '#059669');
    } else if (score >= 40) {
        gradStop1.setAttribute('stop-color', '#fbbf24');
        gradStop2.setAttribute('stop-color', '#f59e0b');
    } else {
        gradStop1.setAttribute('stop-color', '#f87171');
        gradStop2.setAttribute('stop-color', '#ef4444');
    }

    const offset = circumference - (score / 100) * circumference;
    setTimeout(() => {
        ring.style.strokeDashoffset     = offset;
        ringGlow.style.strokeDashoffset = offset;
    }, 100);

    // Count up animation
    let current = 0;
    const duration = 1400;
    const startTime = performance.now();
    function step(now) {
        const elapsed  = now - startTime;
        const progress = Math.min(elapsed / duration, 1);
        // Ease out
        const eased    = 1 - Math.pow(1 - progress, 3);
        current        = Math.round(eased * score);
        display.textContent = current + '%';
        if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
}

function animateBar(id, value) {
    setTimeout(() => {
        document.getElementById(id).style.width = value + '%';
    }, 200);
}

// ═══════════════════════════════════════════
// SKILLS RENDERING
// ═══════════════════════════════════════════
function renderSkills(paneId, skills, type) {
    const pane = document.getElementById(paneId);
    pane.innerHTML = '';

    if (!skills || skills.length === 0) {
        pane.innerHTML = '<span class="empty-state">None found for this category</span>';
        return;
    }

    skills.forEach((skill, i) => {
        const chip = document.createElement('span');
        chip.className = `skill-chip skill-chip--${type}`;
        chip.textContent = skill;
        chip.style.animationDelay = `${i * 30}ms`;
        chip.title = skill;
        pane.appendChild(chip);
    });
}

// ═══════════════════════════════════════════
// TABS
// ═══════════════════════════════════════════
function showTab(name) {
    document.querySelectorAll('.skills-tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.skills-pane').forEach(p => p.classList.remove('active'));
    document.getElementById(`tab-${name}`).classList.add('active');
    document.getElementById(`pane-${name}`).classList.add('active');
}

// ═══════════════════════════════════════════
// RECOMMENDATION
// ═══════════════════════════════════════════
function showRecommendation(data) {
    const box = document.getElementById('recommendationBox');
    const score = data.match_score;
    const missing = data.missing_skills;

    let message = '';

    if (score >= 80) {
        message = `<div class="rec-title">💡 Recommendation</div>
            Your resume strongly aligns with this role. Consider tailoring your summary 
            section to explicitly mention the job title. ${missing.length > 0
                ? `Adding <strong>${missing.slice(0,3).join(', ')}</strong> could push you to near-perfect.`
                : 'You have excellent coverage of all required skills.'}`;
    } else if (score >= 55) {
        message = `<div class="rec-title">💡 Recommendation</div>
            Good foundation — focus on adding the missing skills to your resume where honest. 
            ${missing.length > 0
                ? `Priority additions: <strong>${missing.slice(0,4).join(', ')}</strong>.`
                : ''} 
            Rewrite your work experience bullets to include more role-specific keywords.`;
    } else {
        message = `<div class="rec-title">💡 Recommendation</div>
            Significant skill gap detected. Don't be discouraged — focus on upskilling in 
            ${missing.length > 0 ? `<strong>${missing.slice(0,3).join(', ')}</strong>` : 'key areas'} 
            through online courses or projects. Consider targeting roles that better match your 
            current skill set while building towards this one.`;
    }

    box.innerHTML = message;
    box.classList.add('visible');
}

// ═══════════════════════════════════════════
// VERDICT
// ═══════════════════════════════════════════
function getVerdict(score) {
    if (score >= 80) return {
        title: '🎉 Excellent Match',
        desc:  'Your resume is highly aligned with this role. You\'re a strong candidate — apply with confidence.'
    };
    if (score >= 65) return {
        title: '👍 Good Match',
        desc:  'Solid alignment with a few gaps. Addressing the missing skills will significantly strengthen your application.'
    };
    if (score >= 45) return {
        title: '⚠️ Moderate Match',
        desc:  'Notable skill gaps exist. Focus on the missing skills section and consider tailoring your resume more specifically.'
    };
    return {
        title: '📉 Low Match',
        desc:  'Significant gaps between your profile and this role. Consider upskilling or targeting a better-matched position.'
    };
}

// ═══════════════════════════════════════════
// COPY REPORT
// ═══════════════════════════════════════════
function copyResults() {
    if (!lastResult) return;
    const d = lastResult;
    const report = `RESUME ANALYSIS REPORT
═══════════════════════════
Match Score:    ${d.match_score}%
Semantic Score: ${d.semantic_score}%
Skill Score:    ${d.skill_score}%

✅ MATCHED SKILLS (${d.matched_skills.length})
${d.matched_skills.join(', ') || 'None'}

❌ MISSING SKILLS (${d.missing_skills.length})
${d.missing_skills.join(', ') || 'None'}

📄 ALL RESUME SKILLS (${d.resume_skills.length})
${d.resume_skills.join(', ') || 'None'}

Generated by ResumeAI`;

    navigator.clipboard.writeText(report).then(() => {
        showToast('Report copied to clipboard!');
    }).catch(() => {
        showToast('Could not copy. Try again.', 'error');
    });
}

// ═══════════════════════════════════════════
// RESET
// ═══════════════════════════════════════════
function resetAnalyzer() {
    // Reset form
    document.getElementById('resumeFile').value = '';
    document.getElementById('jobInput').value   = '';
    document.getElementById('charCount').textContent = '0 characters';

    // Reset upload UI
    const zone    = document.getElementById('uploadZone');
    const idle    = document.getElementById('uploadIdle');
    const success = document.getElementById('uploadSuccess');
    zone.classList.remove('has-file');
    idle.classList.remove('hidden');
    success.classList.add('hidden');

    // Hide results
    document.getElementById('resultsPanel').classList.add('hidden');

    // Hide recommendation
    const rec = document.getElementById('recommendationBox');
    rec.classList.remove('visible');

    // Reset status
    updateStatus('Ready', false);
    lastResult = null;

    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// ═══════════════════════════════════════════
// UI HELPERS
// ═══════════════════════════════════════════
function showError(msg) {
    const banner = document.getElementById('errorBanner');
    document.getElementById('errorText').textContent = msg;
    banner.classList.remove('hidden');
    banner.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function hideError() {
    document.getElementById('errorBanner').classList.add('hidden');
}

function setLoading(isLoading) {
    const btn      = document.getElementById('analyzeBtn');
    const defaults = document.getElementById('btnDefault');
    const loading  = document.getElementById('btnLoading');

    btn.disabled = isLoading;
    defaults.classList.toggle('hidden', isLoading);
    loading.classList.toggle('hidden', !isLoading);
}

function showToast(msg, type = 'success') {
    const toast = document.getElementById('toast');
    document.getElementById('toastText').textContent = msg;

    toast.classList.remove('hidden', 'toast-out');
    toast.style.borderColor = type === 'error'
        ? 'rgba(248,113,113,0.3)'
        : 'rgba(52,211,153,0.3)';

    clearTimeout(toast._timer);
    toast._timer = setTimeout(() => {
        toast.classList.add('toast-out');
        setTimeout(() => toast.classList.add('hidden'), 300);
    }, 3000);
}
