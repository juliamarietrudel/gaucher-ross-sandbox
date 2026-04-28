// Cookie Banner

// --- COPYRIGHTS NOTICE ---
// Original code by sinnwerkstatt
// Source: https://github.com/sinnwerkstatt/django-cookiebanner
// License: GPLv3


document.addEventListener('DOMContentLoaded', function () {
    let cookiebannerModal = document.getElementById('cookiebanner-modal');
    const cookiegroups = JSON.parse(cookiebannerModal.dataset.cookiegroups);

    function getCookie(name) {
        let cookieArray = document.cookie.split(';');
        for (let i = 0; i < cookieArray.length; i++) {
            let cookie = cookieArray[i];
            while (cookie.charAt(0) == ' ') {
                cookie = cookie.substring(1);
            }
            if (cookie.indexOf(name + '=') == 0) {
                return cookie.substring(name.length + 1, cookie.length);
            }
        }
        return '';
    }

    function setCookie(name, value, days) {
        let expires = '';
        if (days) {
            let date = new Date();
            date.setTime(date.getTime() + (days * 24 * 60 * 60 * 1000));
            expires = '; expires=' + date.toUTCString();
        }
        document.cookie = name + '=' + (value || '') + expires + '; path=/';
    }

    function restoreCheckboxStates() {
        const savedCookieValue = getCookie('cookiebanner');
        if (savedCookieValue) {
            const savedValues = savedCookieValue.split(',');
            document.querySelectorAll('#cookiebanner-form input[type=\'checkbox\']').forEach((checkbox) => {
                checkbox.checked = savedValues.includes(checkbox.name);
            });
        } else {
            // Show the modal if no cookiebanner cookie
            cookiebannerModal.classList.remove('hidden');
        }
    }

    restoreCheckboxStates();

    document.getElementById('cookie-button').addEventListener('click', function () {
        cookiebannerModal.classList.toggle('hidden');
    });

    // Collapse of cookie details
    document.querySelectorAll('a[data-toggle=\'cookiebanner-collapse\']').forEach(function (cookiebannerCollapse) {
        cookiebannerCollapse.addEventListener('click', function () {
            event.preventDefault();
            const targetId = event.target.getAttribute('href').substring(1);
            const detailElement = document.getElementById(targetId);
            if (detailElement) {
                detailElement.classList.toggle('show');
            }
        });
    });

    // Submit buttons
    document.querySelectorAll('.cookiebanner-submit').forEach((button) => {
        button.addEventListener('click', function (event) {
            event.preventDefault();
            let enable_cookies = [];
            if (button.name === 'enable_all') {
                enable_cookies = cookiegroups.map(group => group.id);
            } else if (button.name === 'essential_only') {
                enable_cookies = cookiegroups.filter(obj => { return !obj.optional; }).map(group => group.id);
            } else {
                document.querySelectorAll('#cookiebanner-form input[type=\'checkbox\']:checked').forEach((checkbox) => {
                    enable_cookies.push(checkbox.name);
                });
            }

            setCookie('cookiebanner', enable_cookies.join(','), 365);
            window.location.reload();
        });
    });
});

