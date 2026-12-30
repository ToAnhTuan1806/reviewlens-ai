# Trạng thái nền tảng dự án — Foundation Status

## 1. Tiến độ theo giai đoạn

| Giai đoạn | Mô tả | Trạng thái |
| :--- | :--- | :---: |
| `RL-F01` | Repository Foundation | COMPLETED |
| `RL-F02` | Environment Setup & Readiness Audit | ACCEPTED |
| `RL-F03` | Technology Baseline & Compatibility Review | OWNER APPROVED |
| `RL-BASE` | Base Project Implementation (gộp `RL-F04`..`RL-F07`) | COMPLETED (merged vào `dev`: `d37a080` → `e90e40a`) |
| `RL-F08` | Final Integration Verification & Team Handover Readiness | **FOUNDATION INTEGRATION VERIFIED — PENDING OWNER MERGE & BRANCH SYNC** |

## 2. Kết quả nghiệm thu tích hợp RL-F08 (trên nhánh `dev`, commit `e90e40a6...`)

- **Cổng nghiệm thu (`F08-01` → `F08-20`):** **18 PASS, 2 WARNING, 0 FAIL**.
- **Automated Tests cục bộ:** **21/21 PASS** (Vitest 4/4, Playwright E2E 1/1, Backend Pytest 7/7, AI Service Pytest 4/4, ML Pytest 4/4, MLOps Pytest 1/1; Ruff & ESLint 0 lỗi).
- **Live HTTP Probes (`reviewlens-dev`):** **11/11 PASS** (Frontend `200`, Backend `/health` & `/ready` & `/docs` & `/api/v1/system/status` `200`, AI Service `/health` & `/api/v1/models/status` `200`, AI Service `/ready` & `/predict` `503 MODEL_NOT_READY`, Nginx reverse proxy `200`, MLflow `/health` `200`).
- **Remote CI (GitHub Actions):** **15/15 remote CI jobs PASS** (3/3 workflow runs `success` trên `feature/tuan`, PR #1 và `dev`).
- **Docker Compose (`reviewlens-dev`, kèm profile `mlops`):** **5/5 Docker containers healthy** (`postgres:18.7-bookworm`, `ai-service`, `backend`, `frontend`, `mlflow`).
- **DVC:** Owner đã chạy `dvc init`; `.dvc/config`, `.dvc/.gitignore`, `.dvcignore` đã được Git theo dõi.
- **Xử lý cảnh báo tài liệu:** Cảnh báo `README.md` (`uv run --no-sync uvicorn` cho AI Service trên host) đã được xử lý trong bản vá tài liệu `RL-BASE-FINAL-FIX`.

## 3. Cảnh báo tồn đọng cần theo dõi (Remaining Warnings)

- **Cảnh báo `npm audit` (`devDependencies` — trạng thái `WARNING`, chưa đánh dấu security PASS toàn bộ):**
  - Chuỗi phụ thuộc: `jsdom` → `parse5` (chỉ dùng cho môi trường test Vitest trong `devDependencies`).
  - Advisory: `GHSA-wp8c-jm64-5g84`.
  - Mức độ: **2 High findings** trong `devDependencies` (`npm audit`).
  - **Production dependency audit (`npm audit --omit=dev`):** **0 findings**.
  - Hướng xử lý: Không tự ý chạy `npm audit fix --force` (breaking upgrade `jsdom`); tiếp tục theo dõi để xử lý trong đợt bảo trì phụ thuộc (`dependency maintenance`).

## 4. Hạng mục chưa thực hiện (giữ nguyên ranh giới nghiệp vụ)

- Chưa có bảng dữ liệu, migration, trang hay endpoint nghiệp vụ.
- Chưa có dataset thật, pretrained checkpoint hay mô hình đã huấn luyện.
- Chưa merge `dev` → `main` và chưa đồng bộ nhánh cho 3 thành viên còn lại (chờ Owner thực hiện).
