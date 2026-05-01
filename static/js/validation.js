// Election Assistant - Validation JS

function validateEPIC(epic) {
    return /^[A-Z]{3}[0-9]{7}$/.test(epic.toUpperCase());
}

function validatePhone(phone) {
    return /^[6-9][0-9]{9}$/.test(phone);
}

function validateEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

// Live EPIC validation feedback
document.addEventListener('DOMContentLoaded', () => {
    const epicField = document.querySelector('input[name="epic"]');
    if (epicField) {
        epicField.addEventListener('input', (e) => {
            const val = e.target.value.toUpperCase();
            e.target.value = val;
            if (val.length === 10) {
                if (validateEPIC(val)) {
                    epicField.style.borderColor = '#27ae60';
                } else {
                    epicField.style.borderColor = '#e74c3c';
                }
            } else {
                epicField.style.borderColor = '';
            }
        });
    }
});
