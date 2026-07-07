document.addEventListener('DOMContentLoaded', function() {
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar-wrapper');
    const pageContent = document.getElementById('page-content-wrapper');

    if (sidebarToggle) {
        sidebarToggle.addEventListener('click', function(e) {
            e.preventDefault();
            if (window.innerWidth <= 768) {
                sidebar.classList.toggle('toggled');
                pageContent.classList.toggle('toggled');
            } else {
                sidebar.classList.toggle('collapsed');
                if (sidebar.classList.contains('collapsed')) {
                    sidebar.style.marginLeft = '-' + sidebar.offsetWidth + 'px';
                    pageContent.style.marginLeft = '0';
                } else {
                    sidebar.style.marginLeft = '0';
                    pageContent.style.marginLeft = sidebar.offsetWidth + 'px';
                }
            }
        });
    }

    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const btn = alert.querySelector('.btn-close');
            if (btn) btn.click();
        }, 5000);
    });

    const tooltips = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltips.forEach(function(el) {
        new bootstrap.Tooltip(el);
    });
});

function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

function getRandomColor() {
    const colors = ['#2196F3', '#4CAF50', '#FFC107', '#FF5722', '#9C27B0', '#00BCD4', '#E91E63', '#3F51B5'];
    return colors[Math.floor(Math.random() * colors.length)];
}

function getEfficiencyColor(eff) {
    if (eff >= 100) return 'success';
    if (eff >= 80) return 'warning';
    return 'danger';
}
