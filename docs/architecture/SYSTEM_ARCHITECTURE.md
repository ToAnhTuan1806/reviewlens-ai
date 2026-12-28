# Kiến trúc hệ thống — ReviewLens AI (`RL-BASE`)

## 1. Tổng quan kiến trúc

ReviewLens AI áp dụng kiến trúc phân tách dịch vụ đơn giản trong một **Monorepo**, phù hợp quy mô nhóm 4 sinh viên Full-stack và đáp ứng đồng thời CLO1 (thực nghiệm ML) và CLO2 (MLOps + CI/CD + triển khai container):

```text
[Trình duyệt người dùng]
         |
         v  HTTP (relative /api/*)
[Frontend — React/Vite + Nginx]
         |
         v  Reverse proxy /api/* -> http://backend:8000
[Backend API — FastAPI + SQLAlchemy 2.x (Sync)]
     |                                    |
     v  SQL (psycopg 3)                   v  HTTP (httpx + timeout)
[PostgreSQL 18.7 (Docker)]       [AI Service — FastAPI + PyTorch CPU]
                                          ^
                                          | (Pha sau: load artifact đã duyệt)
                    [ML Pipeline (ml/) + MLflow + DVC (mlops/)]
```

## 2. Ranh giới từng thành phần

| Thành phần | Trách nhiệm | Không đảm nhiệm |
| :--- | :--- | :--- |
| `frontend/` | Giao diện người dùng, routing, state server (TanStack Query), hiển thị kết quả và biểu đồ | Không truy cập trực tiếp Database hoặc gọi trực tiếp AI Service |
| `backend/` | Xác thực, nghiệp vụ chính, quản lý CSDL PostgreSQL qua SQLAlchemy/Alembic, gọi sang AI Service | Không tải trực tiếp mô hình PyTorch/Transformers nặng trong tiến trình API |
| `ai-service/` | Đóng gói suy luận mô hình cảm xúc và chủ đề, quản lý trạng thái model (`SERVICE_UP`, `MODEL_NOT_LOADED`, `MODEL_READY`) | Không quản lý user/product/database nghiệp vụ |
| `ml/` | Tiền xử lý dữ liệu, huấn luyện 4 nhóm mô hình, đánh giá chuẩn hóa và xuất artifact | Không phục vụ request HTTP trực tiếp từ người dùng |
| `mlops/` | Quản lý phiên bản dữ liệu (DVC) và theo dõi thực nghiệm (MLflow local-first) | Không chứa logic ứng dụng web |

## 3. Chiến lược cô lập môi trường

- **4 môi trường Python `3.12` độc lập (`uv.lock` riêng):** `backend/.venv`, `ai-service/.venv`, `ml/.venv`, `mlops/.venv` để loại trừ hoàn toàn xung đột phụ thuộc và giữ image Docker gọn nhẹ.
- **Mạng & volume Docker cô lập theo `COMPOSE_PROJECT_NAME`:** Mọi cổng host đều bind `127.0.0.1` và cấu hình qua `.env`, tránh đụng PostgreSQL host (`5432`) hoặc dự án khác.
- **Tách biệt CPU và GPU:** Docker, CI và cài đặt mặc định dùng `torch==2.16.0+cpu`; GPU (`torch==2.16.0+cu132`) là tùy chọn riêng cho máy có NVIDIA RTX khi huấn luyện trong `ml/`.
