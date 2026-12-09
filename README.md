# FlowCorp Hub

Ứng dụng web quản lý tài liệu nội bộ đơn giản được xây dựng để thực hành lập trình ứng dụng web (**Web App**).

## 1. Công nghệ sử dụng

- **Backend:** Python, Flask, MySQL
- **Frontend:** HTML, JavaScript (`Fetch API`)
- **Xác thực:** Session Cookie (Frontend được phục vụ trực tiếp qua Flask tại `/ui/...` để giữ cùng origin).

## 2. Cấu trúc thư mục

```text
flowcorp_hub/
├── backend/
│   ├── app.py              # Khởi tạo Flask, CORS, đăng ký Blueprint và route /ui/...
│   ├── config.py           # Cấu hình SECRET_KEY và kết nối MySQL
│   ├── db.py               # Hàm kết nối database
│   └── routes/
│       ├── auth_routes.py  # API đăng ký, đăng nhập, đăng xuất
│       └── doc_routes.py   # API danh sách, tạo, xem, xóa tài liệu
│
├── frontend/
│   ├── register.html       # Trang đăng ký
│   ├── login.html          # Trang đăng nhập
│   ├── dashboard.html      # Trang quản lý tài liệu
│   └── js/
│       ├── api.js          # Hàm fetch() dùng chung (kèm credentials: "include")
│       ├── register.js     # Xử lý đăng ký
│       ├── login.js        # Xử lý đăng nhập
│       └── dashboard.js    # Xử lý CRUD tài liệu & đăng xuất
│
└── README.md
```

## 3. Chức năng chính

- **Tài khoản:** Đăng ký, đăng nhập (lưu session), đăng xuất.
- **Tài liệu:** Xem danh sách, tạo mới, xem chi tiết và xóa tài liệu của cá nhân.

## 4. Danh sách API & Routes

### Giao diện (UI)

- `GET /ui/login.html` – Trang đăng nhập (mặc định khi vào `/ui`)
- `GET /ui/register.html` – Trang đăng ký
- `GET /ui/dashboard.html` – Trang quản lý tài liệu
- `GET /` – Kiểm tra trạng thái server và MySQL

### API Xác thực (`auth_routes.py`)

- `POST /api/auth/register` – Đăng ký tài khoản
- `POST /api/auth/login` – Đăng nhập
- `POST /api/auth/logout` – Đăng xuất

### API Tài liệu (`doc_routes.py`)

- `GET /api/docs` – Lấy danh sách tài liệu của user hiện tại
- `POST /api/docs` – Tạo tài liệu mới
- `GET /api/docs/<id>` – Xem chi tiết tài liệu
- `DELETE /api/docs/<id>` – Xóa tài liệu

## 5. Hướng dẫn cài đặt & chạy dự án

### Bước 1: Chuẩn bị Database (MySQL)

Tạo database mới (ví dụ `flowcorp_hub`) và chạy câu lệnh SQL sau để tạo 2 bảng `users` và `documents`:

```sql
CREATE DATABASE IF NOT EXISTS flowcorp_hub;
USE flowcorp_hub;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

CREATE TABLE documents (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    user_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### Bước 2: Cấu hình kết nối

Mở file `backend/config.py` và điền thông tin MySQL của bạn (`DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`) cùng `SECRET_KEY`.

### Bước 3: Cài đặt thư viện Python

Mở terminal tại thư mục gốc `flowcorp_hub/`, tạo môi trường ảo (khuyên dùng) và cài các gói cần thiết:

```bash
# Tạo và kích hoạt môi trường ảo (Windows)
python -m venv venv
venv\Scripts\activate

# Cài đặt thư viện
pip install flask mysql-connector-python werkzeug
```

### Bước 4: Khởi chạy ứng dụng

Di chuyển vào thư mục `backend` và chạy server:

```bash
cd backend
python app.py
```

Sau khi server chạy thành công tại cổng `5000`, mở trình duyệt và truy cập:

- **Trang đăng nhập:** `http://127.0.0.1:5000/ui/login.html`
- **Kiểm tra server & DB:** `http://127.0.0.1:5000/`

## 6. Ghi chú bảo mật (AppSec)

- **SQL Injection:** Dùng Parameterized Queries cho các câu lệnh SQL.
- **IDOR / Phân quyền:** Kiểm tra `user_id` từ session khi xem hoặc xóa tài liệu (`WHERE id = %s AND user_id = %s`).
- **XSS:** Dùng `.textContent` thay vì `.innerHTML` khi hiển thị dữ liệu lên giao diện.
