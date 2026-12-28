# Quy ước Cơ sở dữ liệu — ReviewLens AI

## 1. Hệ quản trị & Cô lập môi trường

- **Image chuẩn:** `postgres:18.7-bookworm` chạy trong Docker Compose.
- **Volume mount bắt buộc (PostgreSQL 18):** `/var/lib/postgresql` (không mount `/var/lib/postgresql/data`).
- **Không dùng cổng `5432`** trên máy Windows để tránh xung đột với PostgreSQL cài sẵn; cổng mặc định nhóm là `127.0.0.1:5433`.
- **Driver & ORM:** `psycopg[binary] 3.3.11` + `SQLAlchemy 2.1.10` (chế độ synchronous), connection string `postgresql+psycopg://...`.

## 2. Quy ước đặt tên (Naming Conventions)

- Tên bảng: `snake_case`, số nhiều (ví dụ: `users`, `products`, `reviews`, `analysis_results`).
- Tên cột: `snake_case`, rõ nghĩa; khóa chính `id`; khóa ngoại `<singular_table>_id`.
- Dấu thời gian: `created_at`, `updated_at` kiểu `TIMESTAMPTZ` (lưu UTC).
- Tránh dùng từ khóa SQL làm tên cột.

## 3. Quy ước Alembic Migration

- Toàn bộ thay đổi lược đồ CSDL phải đi qua **Alembic** (`backend/alembic/versions/`), không sửa tay bảng trực tiếp trong PostgreSQL.
- Tên file migration rõ ràng theo thứ tự phát triển, có đủ `upgrade()` và `downgrade()`.
- Phối hợp thứ tự migration trên nhánh `dev`: khi merge PR có migration mới, các thành viên cập nhật nhánh của mình để tránh phân nhánh (multiple Alembic heads).
- Ở giai đoạn `RL-BASE`, chưa có bất kỳ bảng hay migration nghiệp vụ nào (`alembic heads` rỗng).
