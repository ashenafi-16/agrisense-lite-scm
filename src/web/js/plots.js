/* CI ID: AGRI-SRC-010 | Version: 1.2 */
// Plot list page and the core action "Check Plot Health".

const $ = (id) => document.getElementById(id);
let selectedPlot = null;

// CR-003: the session token from the login page is sent with every request
const token = sessionStorage.getItem("agrisense.token");

function goToLogin() {
  sessionStorage.removeItem("agrisense.token");
  sessionStorage.removeItem("agrisense.user");
  window.location.href = "index.html";
}

async function api(method, path, body) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = "Bearer " + token;
  const res = await fetch(path, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = await res.json().catch(() => ({}));
  if (res.status === 401 && path !== "/api/logout") goToLogin(); // CR-003: session expired or missing
  return { ok: res.ok, status: res.status, data };
}

async function logout() {
  await api("POST", "/api/logout");
  goToLogin();
}

async function showVersion() {
  const { ok, data } = await api("GET", "/api/version");
  if (ok) $("app-version").textContent = "v" + data.version;
}

function cell(row, text) {
  const td = document.createElement("td");
  td.textContent = text;
  row.appendChild(td);
}

async function loadPlots() {
  const { ok, data } = await api("GET", "/api/plots");
  if (!ok) {
    $("list-message").textContent = data.error || "Could not load plots";
    return;
  }
  const tbody = $("plot-rows");
  tbody.innerHTML = "";
  for (const plot of data.plots) {
    const row = document.createElement("tr");
    row.dataset.id = plot.id;
    cell(row, plot.id);
    cell(row, plot.name);
    cell(row, plot.location);
    cell(row, plot.crop);
    cell(row, plot.area_ha);
    cell(row, plot.latest_reading.date);
    const td = document.createElement("td");
    const button = document.createElement("button");
    button.className = "btn-small";
    button.textContent = "Check";
    button.addEventListener("click", () => selectPlot(plot));
    td.appendChild(button);
    row.appendChild(td);
    tbody.appendChild(row);
  }
}

function selectPlot(plot) {
  selectedPlot = plot;
  document.querySelectorAll("#plot-rows tr").forEach((tr) => {
    tr.classList.toggle("selected", tr.dataset.id === plot.id);
  });
  $("check-hint").hidden = true;
  $("check-form").hidden = false;
  $("result").hidden = true;
  $("check-message").textContent = "";
  $("selected-name").textContent = plot.name;
  $("selected-id").textContent = plot.id;
  $("nir").value = plot.latest_reading.nir;
  $("red").value = plot.latest_reading.red;
}

async function runCheck(event) {
  event.preventDefault();
  $("check-message").textContent = "";
  $("result").hidden = true;

  const body = {};
  if ($("nir").value !== "") body.nir = Number($("nir").value);
  if ($("red").value !== "") body.red = Number($("red").value);

  const { ok, data } = await api("POST", `/api/plots/${selectedPlot.id}/check`, body);
  if (!ok) {
    // CR-001: show the server's explanation (e.g. "NIR reflectance must be between 0 and 1")
    $("check-message").textContent = data.error || "Health check failed. Please try again.";
    return;
  }
  $("res-ndvi").textContent = data.ndvi.toFixed(3);
  $("res-status").textContent = data.status;
  $("res-status").className = "badge " + data.status;
  $("res-advice").textContent = data.advice;
  $("res-crops").textContent = data.suitable_crops.length ? data.suitable_crops.join(", ") : "None";
  $("result").hidden = false;
}

document.addEventListener("DOMContentLoaded", () => {
  if (!token) {
    goToLogin(); // CR-003: not logged in
    return;
  }
  $("current-user").textContent = sessionStorage.getItem("agrisense.user") || "";
  $("check-form").addEventListener("submit", runCheck);
  $("logout-button").addEventListener("click", logout);
  showVersion();
  loadPlots();
});
