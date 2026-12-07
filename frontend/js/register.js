// Lay cac phan tu tren giao dien can thao tac
const registerForm = document.getElementById("register-form");
const usernameInput = document.getElementById("reg-username");
const passwordInput = document.getElementById("reg-password");
const messageBox = document.getElementById("message");

function showMessage(text) {
  if (messageBox) {
    messageBox.textContent = text;
  }
}

if (registerForm) {
  registerForm.addEventListener("submit", async (event) => {
    // Chan trinh duyet tu dong load lai trang khi submit form
    event.preventDefault();

    const username = usernameInput.value.trim();
    const password = passwordInput.value;

    if (!username || !password) {
      showMessage("Vui long nhap day du username va password.");
      return;
    }

    const result = await apiRequest("/api/auth/register", "POST", {
      username,
      password,
    });

    if (result.ok) {
      showMessage(
        result.data.message ||
          "Dang ky thanh cong! Ban co the sang trang Dang nhap.",
      );
      registerForm.reset();
    } else {
      showMessage(result.data.error || "Dang ky that bai.");
    }
  });
}
