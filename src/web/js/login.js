/* CI ID: AGRI-SRC-009 | Version: 1.0 */
// Login page: sends the credentials to /api/login and opens the plot list on success.

async function showVersion() {
  try {
    const res = await fetch("/api/version");
    const data = await res.json();
    document.getElementById("app-version").textContent = "v" + data.version;
  } catch (err) {
    /* version display is optional */
  }
}

document.getElementById("login-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = document.getElementById("login-message");
  message.textContent = "";

  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value;

  try {
    const res = await fetch("/api/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, password }),
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) {
      message.textContent = data.error || "Login failed";
      return;
    }
    sessionStorage.setItem("agrisense.token", data.token);
    sessionStorage.setItem("agrisense.user", data.username);
    window.location.href = "plots.html";
  } catch (err) {
    message.textContent = "Cannot reach the server. Is it running?";
  }
});

showVersion();
