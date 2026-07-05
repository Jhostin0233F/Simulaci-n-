// Variable global para almacenar el acceso al motor
let pyApi = null;

// Función que intenta conectar una y otra vez hasta que funcione
function intentarConectarPython() {
    if (window.pywebview && window.pywebview.api) {
        pyApi = window.pywebview.api;
        console.log("¡Conexión establecida con éxito!");
        return true;
    }
    console.log("Esperando el puente con Python...");
    setTimeout(intentarConectarPython, 500); // Reintenta cada 0.5 segundos
    return false;
}

// Iniciar búsqueda de conexión al cargar la página
window.onload = intentarConectarPython;

async function iniciarSimulacionEstocastica() {
    if (!pyApi) {
        alert("El motor de Python aún no se ha conectado. Espera un segundo.");
        return;
    }

    const parametros = {
        metodo: "Cuadrados Medios",
        iteraciones: parseInt(document.getElementById('input-samples').value) || 10,
        semilla: document.getElementById('input-seed1').value
    };

    try {
        // Llamada directa al objeto que ya verificamos que existe
        const response = await pyApi.ejecutar_simulacion_estocastica(parametros);

        if (response.error) {
            alert("Error del sistema: " + response.error);
            return;
        }

        // Renderizado directo en tu tabla
        const tablaBody = document.getElementById('tabla-resultados-body');
        tablaBody.innerHTML = ""; // Limpiar antes de llenar

        response.tabla_metodo.forEach(fila => {
            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${fila.iteracion}</td>
                <td>${fila.xi_completo}</td>
                <td>${fila.xi_medio}</td>
                <td>${typeof fila.pseudo === 'number' ? fila.pseudo.toFixed(5) : fila.pseudo}</td>
            `;
            tablaBody.appendChild(tr);
        });

    } catch (e) {
        console.error("Error crítico:", e);
    }
}