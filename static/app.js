const form = document.getElementById("user-form");
const formTitle = document.getElementById("form-title");
const submitBtn = document.getElementById("submit-btn");
const cancelBtn = document.getElementById("cancel-btn");
const formError = document.getElementById("form-error");
const userIdInput = document.getElementById("user-id");
const nombreInput = document.getElementById("nombre");
const apellidoInput = document.getElementById("apellido");
const legajoInput = document.getElementById("legajo");
const emailInput = document.getElementById("email");
const tbody = document.getElementById("users-tbody");
const refreshBtn = document.getElementById("refresh-btn");
const healthEl = document.getElementById("health");
const healthText = document.getElementById("health-text");

async function checkHealth() {
  try {
    const res = await fetch("/health");
    if (!res.ok) throw new Error();
    const data = await res.json();
    healthEl.className = "health ok";
    healthText.textContent = `OK (${data.env || "?"})`;
  } catch {
    healthEl.className = "health fail";
    healthText.textContent = "DOWN";
  }
}

async function loadUsers() {
  tbody.innerHTML = `<tr><td colspan="6" class="muted">Cargando...</td></tr>`;
  try {
    const res = await fetch("/users");
    if (!res.ok) throw new Error("Error al cargar usuarios");
    const users = await res.json();
    if (!users.length) {
      tbody.innerHTML = `<tr><td colspan="6" class="muted">Sin usuarios</td></tr>`;
      return;
    }
    tbody.innerHTML = users.map(renderRow).join("");
  } catch (e) {
    tbody.innerHTML = `<tr><td colspan="6" class="error">${e.message}</td></tr>`;
  }
}

function renderRow(u) {
  return `
    <tr>
      <td>${escapeHtml(u.nombre)}</td>
      <td>${escapeHtml(u.apellido)}</td>
      <td>${escapeHtml(u.legajo)}</td>
      <td>${escapeHtml(u.email)}</td>
      <td class="mono">${u.id}</td>
      <td class="row-actions">
        <button data-action="edit" data-id="${u.id}">Editar</button>
        <button data-action="delete" data-id="${u.id}" class="danger">Eliminar</button>
      </td>
    </tr>`;
}

function escapeHtml(s) {
  return String(s ?? "").replace(/[&<>"']/g, (c) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  }[c]));
}

function setEditMode(user) {
  userIdInput.value = user.id;
  nombreInput.value = user.nombre;
  apellidoInput.value = user.apellido;
  legajoInput.value = user.legajo;
  emailInput.value = user.email;
  formTitle.textContent = "Editar usuario";
  submitBtn.textContent = "Guardar";
  cancelBtn.hidden = false;
  formError.hidden = true;
  window.scrollTo({ top: 0, behavior: "smooth" });
}

function resetForm() {
  form.reset();
  userIdInput.value = "";
  formTitle.textContent = "Crear usuario";
  submitBtn.textContent = "Crear";
  cancelBtn.hidden = true;
  formError.hidden = true;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  formError.hidden = true;
  const payload = {
    nombre: nombreInput.value.trim(),
    apellido: apellidoInput.value.trim(),
    legajo: legajoInput.value.trim(),
    email: emailInput.value.trim(),
  };
  const id = userIdInput.value;
  const url = id ? `/users/${id}` : "/users";
  const method = id ? "PUT" : "POST";
  try {
    const res = await fetch(url, {
      method,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
    resetForm();
    await loadUsers();
  } catch (err) {
    formError.textContent = err.message;
    formError.hidden = false;
  }
});

cancelBtn.addEventListener("click", resetForm);
refreshBtn.addEventListener("click", loadUsers);

tbody.addEventListener("click", async (e) => {
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const id = btn.dataset.id;
  if (btn.dataset.action === "edit") {
    const res = await fetch(`/users/${id}`);
    if (!res.ok) return alert("No se pudo cargar el usuario");
    setEditMode(await res.json());
  } else if (btn.dataset.action === "delete") {
    if (!confirm("¿Eliminar usuario?")) return;
    const res = await fetch(`/users/${id}`, { method: "DELETE" });
    if (!res.ok && res.status !== 204) {
      const data = await res.json().catch(() => ({}));
      return alert(data.error || `Error HTTP ${res.status}`);
    }
    await loadUsers();
  }
});

checkHealth();
loadUsers();
