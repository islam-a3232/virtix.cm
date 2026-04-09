// script.js

// Ejemplo: botón de login (solo visual, no hace verificación)
const loginBtn = document.querySelector('.submit-btn');
if (loginBtn) {
    loginBtn.addEventListener('click', (e) => {
        e.preventDefault();
        alert('Login enviado (esto es solo de ejemplo)');
        // Para ir a otra página tras login
        // window.location.href = "juego1.html";
    });
}