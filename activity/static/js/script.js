document.addEventListener('DOMContentLoaded', () => {
    const registroForm = document.getElementById('registroForm');
    const mensajeDiv = document.getElementById('mensaje');

    if (registroForm) {
        registroForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            const formData = {
                nombre: document.getElementById('nombre').value,
                email: document.getElementById('email').value,
                numero: document.getElementById('numero').value,
                fecha_nacimiento: document.getElementById('fecha_nacimiento').value,
                ciudad: document.getElementById('ciudad').value,
                pais: document.getElementById('pais').value,
            };

            try {
                const response = await fetch('/registro', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(formData)
                });

                const data = await response.json();

                if (data.database_error) {
                    showMessage('La base de datos no está disponible. Puedes seguir leyendo la historia.', true);
                    return;
                }

                if (data.success) {
                    window.location.href = '/';
                } else {
                    showMessage(data.message, true);
                }
            } catch (error) {
                showMessage('No se pudo conectar con el servidor.', true);
                console.error('Error:', error);
            }
        });
    }

    function showMessage(message, isError) {
        mensajeDiv.className = `mensaje ${isError ? 'error' : 'success'}`;
        mensajeDiv.textContent = `${isError ? 'X' : 'OK'} ${message}`;
        mensajeDiv.hidden = false;
    }

    document.querySelectorAll('[data-provider]').forEach((button) => {
        button.addEventListener('click', () => {
            showMessage(`El acceso con ${button.dataset.provider} requiere configurar OAuth.`, true);
        });
    });
});
