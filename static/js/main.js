// Election Assistant - Main JS

document.addEventListener('DOMContentLoaded', () => {
    console.log('Election Assistant loaded');

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.5s';
            setTimeout(() => alert.remove(), 500);
        }, 5000);
    });

    // Format EPIC input to uppercase
    const epicInputs = document.querySelectorAll('input[name="epic"], #epicInput');
    epicInputs.forEach(input => {
        input.addEventListener('input', (e) => {
            e.target.value = e.target.value.toUpperCase();
        });
    });
});
