const BASE_URL = "http://127.0.0.1:5000";

function visualizar(data) {
    let tabla = "";

    data.baul.forEach(item => {
        tabla +=`
            <tr data-id = "${item.id_baul}">
                <td>${item.id_baul}</td>
                <td>${item.plataforma}</td>
                <td>${item.usuario}</td>
                <td>${item.clave}</td>
                <td>
                    <!-- Botón para editar -->
                    <button type='button' class="btn btn-info"
                        onclick="location.href = 'edit.html?variable1=${item.id_baul}'"></button>
                        <img src='imagenes/editar.png' height='30' width= '30'/>
                    </button>
                </td>
                <td>
                    <!-- Botón para eliminar -->
                    <button type='button' class="btn btn-warning"
                        onclick="eliminar(${item.id_baul})">
                        <img src='imagenes/delete.png' height='30' width= '30'/>      
                    </button>
                </td> 
            </tr>`;
    });
    document.getElementById('data').innerHTML = tabla;
}

function consulta_general() {
    fetch(`${BASE_URL}/`)//
        .then(response => {
            if (!response.ok) throw new Error(`Error: ${response.status}`);
            return response.json();
        })
        .then(data => visualizar(data))
        .catch(error => console.error('Error:', error));
}

function eliminar(id) {
    fetch(`${BASE_URL}/eliminar/${id}`, {method: 'DELETE'})//
        .then(response => {
            if (!response.ok) throw new Error(`Error: ${response.status}`);
            return response.json();
        })
        .then(res => {
            actualizarDOM(id);
            swal("mensaje",`Registro ${res.mensaje} exitosamente`, "success");
        })
        .catch(error => console.error('Error:', error));
}

function actualizarDOM(id) {
    const row = document.querySelector(`tr[data-id="${id}"]`);
    if (row) row.remove();
}

function registrar() {
    const plat = document.getElementById("plataforma").value;
    const usua = document.getElementById("usuario").value;
    const clav = document.getElementById("clave").value;
    const data = {
        plataforma: plat,
        usuario: usua,
        clave: clav
    };
    fetch(`${BASE_URL}/registro/`, {
        method: "POST",
        body: JSON.stringify(data),
        headers: {
            "Content-Type": "application/json"
        }
    })
    .then(response => {
        if (!response.ok) throw new Error(`Error: ${response.status}`);
        return response.json();
    })
    .then(response => {
        if (response.mensaje === "Error") {
            swal("mensaje", "Error en el registro", "error");   
        } else {
            consulta_general();
            swal("mensaje", "Registro agregado exitosamente", "success");
        }
    })
    .catch(error => console.error('Error', error));
}

function consulta_individual(id) {
    fetch(`${BASE_URL}/consulta_individual/${id}`)
        .then(response => {
            if (!response.ok) throw new Error(`Error: ${response.status}`);
            return response.json();
        })
        .then(data => {
            document.getElementById("plataforma").value = data.baul.plataforma;
            document.getElementById("usuario").value = data.baul.usuario;
            document.getElementById("clave").value = data.baul.clave;
        })
        .catch(error => console.error('Error:', error));
}

function modificar(id) {
    const plat = document.getElementById("plataforma").value;
    const usua = document.getElementById("usuario").value;
    const clav = document.getElementById("clave").value;
    const data = {
        plataforma: plat,
        usuario: usua,
        clave: clav
    };

    fetch(`${BASE_URL}/actualizar/${id}`, {
        method: "PUT",
        body: JSON.stringify(data),
        headers: {
            "Content-Type": "application/json"
        }
    })
    .then(response => {
        if (!response.ok) throw new Error(`Error: ${response.status}`);
        return response.json();
    })
    .then(response => {
        if (response.mensaje === "Error"){
            swal ("Mensaje", "Error al actualizar registro", "error");
        } else {
            consulta_general();
            swal("Mensaje", "Registro actualizado exitosamente", "success");
        }
    })
        .catch(error => console.error('Error:', error));
}