// Lay cac phan tu tren giao dien can thao tac
const loginForm = document.getElementById("login-form");
const usernameInput = document.getElementById("login-username");
const passwordInput = document.getElementById("login-password");
const messageBox = document.getElementById("message");

function showMessage(text) {
  if (messageBox) {
    messageBox.textContent = text;
  }
}

if (loginForm) {
  loginForm.addEventListener("submit", async (event) => {
    // Chan trinh duyet tu dong load lai trang khi submit form
    event.preventDefault();

    const username = usernameInput.value.trim();
    const password = passwordInput.value;

    if (!username || !password) {
      showMessage("Vui long nhap day du username va password.");
      return;
    }

    const result = await apiRequest("/api/auth/login", "POST", {
      username,
      password,
    });

    if (result.ok) {
      // Flask da set session cookie, chuyen sang trang Dashboard
      window.location.href = "dashboard.html";
    } else {
      showMessage(result.data.error || "Dang nhap that bai.");
    }
  });
}
