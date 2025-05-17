// Custom JavaScript for Smart Job Portal

// On page load
document.addEventListener('DOMContentLoaded', function() {
    // Animate cards on scroll
    animateOnScroll();
    
    // Add active class to current nav item
    highlightCurrentNavItem();
    
    // Initialize tooltips if Bootstrap is available
    if (typeof bootstrap !== 'undefined') {
        const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
        const tooltipList = [...tooltipTriggerList].map(tooltipTriggerEl => new bootstrap.Tooltip(tooltipTriggerEl));
    }
    
    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                window.scrollTo({
                    top: targetElement.offsetTop - 70,
                    behavior: 'smooth'
                });
            }
        });
    });
});

// Function to animate elements when they come into view
function animateOnScroll() {
    // Add .fade-in class to cards and step elements
    const elements = document.querySelectorAll('.card, .step');
    elements.forEach(element => {
        element.classList.add('fade-in');
    });
    
    // Check if IntersectionObserver is supported
    if ('IntersectionObserver' in window) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1 });
        
        elements.forEach(element => {
            observer.observe(element);
        });
    } else {
        // Fallback for browsers that don't support IntersectionObserver
        elements.forEach(element => {
            element.classList.add('visible');
        });
    }
}

// Function to highlight current nav item
function highlightCurrentNavItem() {
    const currentPath = window.location.pathname;
    document.querySelectorAll('.navbar-nav .nav-link').forEach(link => {
        const href = link.getAttribute('href');
        if (href && (currentPath === href || currentPath.startsWith(href) && href !== '/')) {
            link.classList.add('active');
        }
    });
}

// Add transition to alerts for nice dismiss effect
document.addEventListener('click', function(e) {
    if (e.target.classList.contains('btn-close') && e.target.closest('.alert')) {
        const alert = e.target.closest('.alert');
        alert.style.opacity = '0';
        setTimeout(() => {
            alert.style.display = 'none';
        }, 300);
    }
}); 