# Trạng thái nền tảng dự án — Foundation Status (`RL-BASE`)

## 1. Tiến độ theo giai đoạn

| Giai đoạn | Mô tả | Trạng thái |
| :--- | :--- | :---: |
| `RL-F01` | Repository Foundation | COMPLETED |
| `RL-F02` | Environment Setup & Readiness Audit | ACCEPTED |
| `RL-F03` | Technology Baseline & Compatibility Review | OWNER APPROVED |
| `RL-BASE` | Base Project Implementation (gộp `RL-F04`..`RL-F07`) | **IMPLEMENTED — PENDING OWNER REVIEW** |
| `RL-F08` | Foundation Acceptance & Team Handover | PENDING (chưa thực hiện) |

## 2. Các thành phần đã hoàn thiện ở mức kỹ thuật (`RL-BASE`)

- **Frontend (`frontend/`):** Khung ứng dụng React 19 + TS 6.0.3 + Vite 8 + Tailwind 4 + shadcn/ui foundation + React Router + TanStack Query + System Status page kết nối thật tới Backend + Unit tests (Vitest) + E2E smoke (Playwright Chromium).
- **Backend (`backend/`):** Khung FastAPI sync + SQLAlchemy 2.1 + Alembic + `psycopg[binary]` 3.3 + `/health`, `/ready` (`SELECT 1`), `/api/v1/system/status` + OpenAPI + Pytest & Ruff.
- **AI Service (`ai-service/`):** Dịch vụ FastAPI độc lập chạy CPU mặc định (`torch==2.16.0+cpu`), phân tách rõ `SERVICE_UP` / `MODEL_NOT_LOADED` / `MODEL_READY`, trả HTTP `503 MODEL_NOT_READY` khi chưa có mô hình.
- **ML Foundation (`ml/`):** Khung thư mục 5 nhóm mô hình, contract dữ liệu/artifact/metadata, hàm đánh giá dùng chung, cấu hình `uv` tách `cpu` / `cu132`.
- **MLOps (`mlops/`):** Môi trường cô lập `dvc==3.68.0` & `mlflow==3.19.0`, hướng dẫn local-first.
- **Docker & CI:** `compose.yaml` (PostgreSQL `18.7-bookworm` mount `/var/lib/postgresql`), 4 `Dockerfile`, `.github/workflows/ci.yml` (CPU-only).

## 3. Hạng mục chưa thực hiện (giữ nguyên ranh giới)

- Chưa có bảng dữ liệu, migration, trang hay endpoint nghiệp vụ.
- Chưa có dataset thật, pretrained checkpoint hay mô hình đã huấn luyện.
- Chưa chạy `dvc init` trong repo (chờ Owner thực hiện cùng Git commit).
- Chưa chạy remote GitHub Actions (đang `PENDING POST-PUSH`).
- Chưa công bố bàn giao chính thức cho 4 thành viên trước `RL-F08`.
