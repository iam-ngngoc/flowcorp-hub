// Lay cac phan tu tren giao dien can thao tac
const messageBox = document.getElementById("message");
const logoutBtn = document.getElementById("logout-btn");
const createDocForm = document.getElementById("create-doc-form");
const docTitleInput = document.getElementById("doc-title");
const docContentInput = document.getElementById("doc-content");
const docDetailBox = document.getElementById("doc-detail");
const docListEl = document.getElementById("doc-list");

function setMessage(text) {
  if (messageBox) {
    messageBox.textContent = text;
  }
}

// Hien thi chi tiet mot tai lieu ra khu vuc #doc-detail
function renderDocDetail(doc) {
  docDetailBox.innerHTML = "";

  const heading = document.createElement("h3");
  heading.textContent = `#${doc.id} - ${doc.title}`;

  const body = document.createElement("p");
  body.textContent = doc.content;

  docDetailBox.appendChild(heading);
  docDetailBox.appendChild(body);
}

// Goi API xem chi tiet tai lieu theo id
async function viewDoc(docId) {
  const result = await apiRequest(`/api/docs/${docId}`, "GET");
  if (!result.ok) {
    setMessage(result.data.error || "Khong tai duoc chi tiet tai lieu.");
    return;
  }

  renderDocDetail(result.data.document);
}

// Goi API xoa tai lieu theo id
async function deleteDoc(docId) {
  const result = await apiRequest(`/api/docs/${docId}`, "DELETE");
  if (!result.ok) {
    setMessage(result.data.error || "Xoa tai lieu that bai.");
    return;
  }

  setMessage(result.data.message || "Da xoa tai lieu.");
  await loadDocs();
}

// Ve danh sach tai lieu ra the <ul id="doc-list">
function renderDocs(documents) {
  docListEl.innerHTML = "";

  if (!documents || documents.length === 0) {
    const emptyItem = document.createElement("li");
    emptyItem.textContent = "Chua co tai lieu nao.";
    docListEl.appendChild(emptyItem);
    return;
  }

  documents.forEach((doc) => {
    const item = document.createElement("li");

    const titleText = document.createElement("span");
    titleText.textContent = `[#${doc.id}] ${doc.title} `;

    const viewBtn = document.createElement("button");
    viewBtn.type = "button";
    viewBtn.textContent = "Xem";
    viewBtn.addEventListener("click", () => viewDoc(doc.id));

    const deleteBtn = document.createElement("button");
    deleteBtn.type = "button";
    deleteBtn.textContent = "Xoa";
    deleteBtn.addEventListener("click", () => deleteDoc(doc.id));

    item.appendChild(titleText);
    item.appendChild(viewBtn);
    item.appendChild(deleteBtn);
    docListEl.appendChild(item);
  });
}

// Tai danh sach tai lieu cua nguoi dung dang dang nhap
async function loadDocs() {
  const result = await apiRequest("/api/docs", "GET");

  if (!result.ok) {
    // Neu chua dang nhap (401), quay ve trang login.html
    if (result.status === 401) {
      window.location.href = "login.html";
      return;
    }
    setMessage(result.data.error || "Khong tai duoc danh sach tai lieu.");
    return;
  }

  renderDocs(result.data.documents);
}

// Xu ly tao tai lieu moi
if (createDocForm) {
  createDocForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const title = docTitleInput.value.trim();
    const content = docContentInput.value.trim();

    if (!title || !content) {
      setMessage("Vui long nhap day du tieu de va noi dung.");
      return;
    }

    const result = await apiRequest("/api/docs", "POST", { title, content });
    if (!result.ok) {
      setMessage(result.data.error || "Tao tai lieu that bai.");
      return;
    }

    setMessage(result.data.message || "Tao tai lieu thanh cong!");
    createDocForm.reset();
    await loadDocs();
  });
}

// Xu ly dang xuat
if (logoutBtn) {
  logoutBtn.addEventListener("click", async () => {
    await apiRequest("/api/auth/logout", "POST");
    window.location.href = "login.html";
  });
}

// Khi mo trang dashboard, tu dong tai danh sach tai lieu
loadDocs();
