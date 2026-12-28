# Hướng dẫn bàn giao nhóm — ReviewLens AI

> **LƯU Ý TRẠNG THÁI:** Tài liệu này chuẩn bị sẵn quy trình bàn giao cho 4 thành viên. **Bàn giao chính thức chỉ có hiệu lực sau khi hoàn tất nghiệm thu `RL-F08` và Owner merge nền tảng vào `dev`.**

## 1. Điều kiện để một thành viên bắt đầu code (Không cần GPU, không cần Worktree)

1. Cài đặt Git, Node.js `26.x`, `uv`, Docker Desktop.
2. Clone repository vào bất kỳ thư mục nào trên máy cá nhân với đúng nhánh `feature/<ten>`.
3. Sao chép `.env.example` -> `.env`.
4. Chạy `uv python install 3.12` và cài các môi trường bằng `uv sync --locked` (dùng `--extra cpu` cho `ai-service/` và `ml/`) + `npm ci` cho `frontend/`.
5. Khởi chạy kiểm chứng nhanh bằng `docker compose up -d --build` và mở `http://127.0.0.1:5173`.

## 2. Quy tắc làm việc song song an toàn

- Luôn làm việc trên nhánh `feature/<ten>`, tạo PR vào `dev` (không push trực tiếp vào `main`).
- Không sửa trực tiếp các tệp nền tảng dùng chung (`compose.yaml`, `.github/workflows/ci.yml`, `backend/app/main.py`, `backend/app/db/*`, `frontend/src/app/*`) nếu chưa thống nhất với Tuấn.
- Không commit `.env`, `.venv/`, `node_modules/`, file dữ liệu lớn hoặc trọng số mô hình.
- Trước khi tạo PR, chạy đủ lệnh lint và test cục bộ cho module mình chạm tới (tham khảo mục 11 trong `README.md`).

## 3. Hạng mục cần Owner hoàn tất trước khi bàn giao sau RL-F08

- Review & commit toàn bộ `RL-BASE` trên `feature/tuan`, push lên GitHub để kích hoạt và kiểm chứng GitHub Actions (`BASE-25`).
- Quyết định chạy `dvc init` tại thư mục gốc repository (nếu muốn kích hoạt DVC ngay ở giai đoạn nền tảng).
- Merge `feature/tuan` -> `dev`, sau đó đồng bộ `dev` sang `feature/thien`, `feature/manh`, `feature/trang`.
