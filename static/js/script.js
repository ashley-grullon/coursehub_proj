// Password visibility toggle
document.querySelectorAll('.password-toggle').forEach(function (button) {
    const input = document.getElementById(button.getAttribute('aria-controls'));
    if (!input) return;
    button.hidden = false;

    button.addEventListener('click', function () {
        const isVisible = input.type === 'text';
        input.type = isVisible ? 'password' : 'text';
        button.setAttribute('aria-pressed', String(!isVisible));
    });
});

// High Contrast Toggle
const contrastBtn = document.querySelector('#contrast-toggle');
if (contrastBtn) {
    contrastBtn.addEventListener('click', function () {
        const isHighContrast = document.body.classList.toggle('high-contrast');
        contrastBtn.setAttribute('aria-pressed', String(isHighContrast));
        contrastBtn.textContent = isHighContrast ? 'Disable High Contrast' : 'Toggle High Contrast';
    });
}

// Code toggle buttons
document.querySelectorAll('.btn-code').forEach(function (btn) {
    btn.addEventListener('click', function () {
        const codeBox = btn.nextElementSibling;
        const isHidden = codeBox.classList.toggle('hidden');
        btn.textContent = isHidden ? 'View Code' : 'Hide Code';
    });
});

// Toggle open/close for folders on the File Repositories page
const folderButtons = document.querySelectorAll('.open-folder-btn');

folderButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
        const filesBox = btn.nextElementSibling;
        const plusSign = btn.querySelector('.plus-sign');
        filesBox.classList.toggle('hidden');
        if (filesBox.classList.contains('hidden')) {
            plusSign.textContent = '+';
        } else {
            plusSign.textContent = '-';
        }
    });
});

