// Password visibility toggle 
document.querySelectorAll('.password-toggle').forEach(function (button) { //  Finds all .password-toggle buttons on the page
    const input = document.getElementById(button.getAttribute('aria-controls')); //  Links each button to its matching password <input> by ID
    if (!input) return; // Safety check in case the input isn't found
    button.hidden = false; //  Unhides the eye button once JavaScript loads

    button.addEventListener('click', function () { //Runs when the user clicks the eye button
        const isVisible = input.type === 'text'; // Checks if the password is currently visible
        input.type = isVisible ? 'password' : 'text'; // Switches input between hidden dots ('password') and plain text ('text')
        button.setAttribute('aria-pressed', String(!isVisible)); // Updates aria-pressed so CSS swaps eye and eye-off icons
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
