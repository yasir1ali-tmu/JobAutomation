// Global State
let currentUser = null;
let currentTheme = 'purple';
let distanceRange = 50;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    initializeApp();
});

function initializeApp() {
    // Load saved theme
    const savedTheme = localStorage.getItem('theme') || 'purple';
    setTheme(savedTheme);
    
    // Setup event listeners
    setupAuthListeners();
    setupThemeListeners();
    setupDashboardListeners();
    
    // Initialize Lucide icons
    if (typeof lucide !== 'undefined') {
        lucide.createIcons();
    }
}

// ========== AUTH FUNCTIONS ==========

function setupAuthListeners() {
    // Tab switching
    const loginTab = document.getElementById('login-tab');
    const signupTab = document.getElementById('signup-tab');
    const loginForm = document.getElementById('login-form');
    const signupForm = document.getElementById('signup-form');
    
    loginTab.addEventListener('click', () => {
        loginTab.classList.add('active');
        signupTab.classList.remove('active');
        loginForm.classList.remove('hidden');
        signupForm.classList.add('hidden');
    });
    
    signupTab.addEventListener('click', () => {
        signupTab.classList.add('active');
        loginTab.classList.remove('active');
        signupForm.classList.remove('hidden');
        loginForm.classList.add('hidden');
    });
    
    // Form submissions
    loginForm.addEventListener('submit', handleLogin);
    signupForm.addEventListener('submit', handleSignup);
    
    // Password toggle
    const toggleButtons = document.querySelectorAll('.toggle-password');
    toggleButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetId = btn.getAttribute('data-target');
            const input = document.getElementById(targetId);
            const icon = btn.querySelector('i');
            
            if (input.type === 'password') {
                input.type = 'text';
                icon.setAttribute('data-lucide', 'eye-off');
            } else {
                input.type = 'password';
                icon.setAttribute('data-lucide', 'eye');
            }
            
            if (typeof lucide !== 'undefined') {
                lucide.createIcons();
            }
        });
    });
    
    // Social login
    const socialButtons = document.querySelectorAll('.social-btn');
    socialButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            const provider = btn.getAttribute('data-provider');
            handleSocialLogin(provider);
        });
    });
}

function handleLogin(e) {
    e.preventDefault();
    
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    
    // Simple validation (in production, this would call backend API)
    if (email && password) {
        currentUser = {
            name: 'Yasir Ali',
            email: email,
            location: 'Richmond Hill, Ontario'
        };
        
        // Save to localStorage
        localStorage.setItem('user', JSON.stringify(currentUser));
        
        // Show dashboard
        showDashboard();
    } else {
        alert('Please fill in all fields');
    }
}

function handleSignup(e) {
    e.preventDefault();
    
    const name = document.getElementById('signup-name').value;
    const email = document.getElementById('signup-email').value;
    const password = document.getElementById('signup-password').value;
    const location = document.getElementById('signup-location').value;
    
    if (name && email && password && location) {
        currentUser = {
            name: name,
            email: email,
            location: location
        };
        
        // Save to localStorage
        localStorage.setItem('user', JSON.stringify(currentUser));
        
        // Show success message
        alert(`✅ Welcome ${name}! Your account has been created.`);
        
        // Show dashboard
        showDashboard();
    } else {
        alert('Please fill in all fields');
    }
}

function handleSocialLogin(provider) {
    alert(`🔗 Connecting with ${provider}...
    
This feature will be integrated with:
• ${provider === 'github' ? 'GitHub OAuth' : ''}
• ${provider === 'linkedin' ? 'LinkedIn API' : ''}
• ${provider === 'mail' ? 'Google OAuth' : ''}

Coming soon!`);
}

function showDashboard() {
    document.getElementById('auth-screen').classList.add('hidden');
    document.getElementById('dashboard-screen').classList.remove('hidden');
    
    // Update user name in sidebar
    const userName = document.querySelector('.user-name');
    if (currentUser && userName) {
        userName.textContent = currentUser.name;
    }
}

// ========== THEME FUNCTIONS ==========

function setupThemeListeners() {
    // Theme button
    const themeBtn = document.getElementById('theme-btn');
    const sidebarThemeBtn = document.getElementById('sidebar-theme-btn');
    const themePanel = document.getElementById('theme-panel');
    const closeTheme = document.getElementById('close-theme');
    
    if (themeBtn) {
        themeBtn.addEventListener('click', () => {
            themePanel.classList.toggle('hidden');
        });
    }
    
    if (sidebarThemeBtn) {
        sidebarThemeBtn.addEventListener('click', () => {
            themePanel.classList.toggle('hidden');
        });
    }
    
    if (closeTheme) {
        closeTheme.addEventListener('click', () => {
            themePanel.classList.add('hidden');
        });
    }
    
    // Theme options
    const themeOptions = document.querySelectorAll('.theme-option');
    themeOptions.forEach(option => {
        option.addEventListener('click', () => {
            const theme = option.getAttribute('data-theme');
            setTheme(theme);
            themePanel.classList.add('hidden');
            
            // Update active state
            themeOptions.forEach(opt => opt.classList.remove('active'));
            option.classList.add('active');
        });
    });
}

function setTheme(theme) {
    currentTheme = theme;
    document.body.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
    
    console.log(`Theme changed to: ${theme}`);
}

// ========== DASHBOARD FUNCTIONS ==========

function setupDashboardListeners() {
    // Logout
    const logoutBtn = document.getElementById('logout-btn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', handleLogout);
    }
    
    // Navigation
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        item.addEventListener('click', () => {
            const page = item.getAttribute('data-page');
            if (page) {
                navigateTo(page);
                
                // Update active state
                navItems.forEach(nav => nav.classList.remove('active'));
                item.classList.add('active');
            }
        });
    });
    
    // Distance range slider
    const rangeSlider = document.getElementById('distance-range');
    const rangeDisplay = document.getElementById('range-display');
    
    if (rangeSlider) {
        rangeSlider.addEventListener('input', (e) => {
            distanceRange = e.target.value;
            rangeDisplay.textContent = distanceRange;
        });
    }
    
    // Start scraping button
    const startScrapingBtn = document.getElementById('start-scraping-btn');
    if (startScrapingBtn) {
        startScrapingBtn.addEventListener('click', startScraping);
    }
    
    // Quick action cards
    const actionCards = document.querySelectorAll('.action-card');
    actionCards.forEach(card => {
        card.addEventListener('click', () => {
            const action = card.getAttribute('data-action');
            handleQuickAction(action);
        });
    });
}

function navigateTo(pageName) {
    // Hide all pages
    const pages = document.querySelectorAll('.page');
    pages.forEach(page => page.classList.remove('active'));
    
    // Show selected page
    const selectedPage = document.getElementById(`page-${pageName}`);
    if (selectedPage) {
        selectedPage.classList.add('active');
    }
    
    console.log(`Navigated to: ${pageName}`);
}

function handleLogout() {
    if (confirm('Are you sure you want to logout?')) {
        localStorage.removeItem('user');
        currentUser = null;
        
        document.getElementById('dashboard-screen').classList.add('hidden');
        document.getElementById('auth-screen').classList.remove('hidden');
        
        // Reset forms
        document.getElementById('login-form').reset();
        document.getElementById('signup-form').reset();
    }
}

function startScraping() {
    alert(`🚀 Starting Job Scraping!

Distance Range: ${distanceRange}km from Richmond Hill

Scraping from:
✅ LinkedIn
✅ Indeed Canada
✅ Glassdoor
✅ Monster.ca
✅ Workopolis
✅ Eluta.ca
✅ Job Bank Canada

This will call your Python scrapers:
• scripts/scrapers/step3_linkedin_scraper.py
• scripts/scrapers/step4_indeed_scraper.py

Integration coming soon!`);
}

function handleQuickAction(action) {
    switch(action) {
        case 'resume':
            navigateTo('resume');
            // Update active nav
            document.querySelectorAll('.nav-item').forEach(nav => {
                nav.classList.remove('active');
                if (nav.getAttribute('data-page') === 'resume') {
                    nav.classList.add('active');
                }
            });
            break;
            
        case 'auto-apply':
            alert(`🤖 Auto-Apply Feature

This will:
1. Match your resume with jobs
2. Calculate compatibility score
3. Auto-fill applications
4. Submit to selected jobs

Coming soon!`);
            break;
            
        case 'analytics':
            navigateTo('analytics');
            // Update active nav
            document.querySelectorAll('.nav-item').forEach(nav => {
                nav.classList.remove('active');
                if (nav.getAttribute('data-page') === 'analytics') {
                    nav.classList.add('active');
                }
            });
            break;
    }
}

// ========== UTILITY FUNCTIONS ==========

function showNotification(message, type = 'info') {
    // Simple notification (can be enhanced with a toast library)
    const icon = type === 'success' ? '✅' : type === 'error' ? '❌' : 'ℹ️';
    alert(`${icon} ${message}`);
}

// Check if user is already logged in
window.addEventListener('load', () => {
    const savedUser = localStorage.getItem('user');
    if (savedUser) {
        try {
            currentUser = JSON.parse(savedUser);
            showDashboard();
        } catch (e) {
            console.error('Error loading saved user:', e);
        }
    }
});