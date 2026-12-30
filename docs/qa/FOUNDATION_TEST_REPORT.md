# Báo cáo Kiểm thử Nền tảng — Foundation Test Report (`RL-BASE`)

- **Ngày thực thi:** `2026-12-28`
- **Worktree / Nhánh:** `F:\PTIT_AI_PROJECT\tuan` (`feature/tuan`)
- **Baseline Commit:** `5076d22e755453dc9c75b14b086a6a93b446d182`
- **Cụm kiểm thử Docker:** `reviewlens-tuan` (`FE 5174`, `BE 8001`, `AI 8101`, `PG 5434`, `MLflow smoke 5001`)

> **Lưu ý:** Toàn bộ dữ liệu kiểm thử trong báo cáo này đều là **TEST ONLY / SMOKE CHECK** để xác minh hạ tầng kỹ thuật. Không phải kết quả huấn luyện hay benchmark mô hình AI thực tế.

---

## 1. Bảng kết quả kiểm chứng `BASE-01` đến `BASE-25`

| Mã | Hạng mục kiểm chứng | Kết quả | Bằng chứng thực tế |
| :--- | :--- | :---: | :--- |
| **BASE-01** | Đúng nhánh và workspace | **PASS** | `F:\PTIT_AI_PROJECT\tuan`, nhánh `feature/tuan`, HEAD `5076d22e...46d182` |
| **BASE-02** | Cài đặt dependencies Frontend | **PASS** | `npm install` (278 gói) & `npm ci` (274 gói), không `--force`, không `--legacy-peer-deps` |
| **BASE-03** | Frontend typecheck, lint, unit tests, build | **PASS** | `tsc -b --noEmit` (0 lỗi), `eslint .` (0 lỗi), `vitest run` (`4/4 passed`), `vite build` (`449ms`) |
| **BASE-04** | Frontend Chromium smoke test | **PASS** | Playwright Chromium `1/1 passed` trên cả Vite preview (`1.8s`) và Docker Nginx `http://127.0.0.1:5174` (`714ms`) |
| **BASE-05** | Backend khởi chạy & `/health` | **PASS** | `GET http://127.0.0.1:8001/health` -> HTTP `200`, `/openapi.json` -> HTTP `200`, `ruff` 0 lỗi, `pytest` `7/7 passed` |
| **BASE-06** | PostgreSQL container health | **PASS** | `postgres:18.7-bookworm` (`reviewlens-tuan-postgres-1`) trạng thái `Up (healthy)`, `data_directory = /var/lib/postgresql/18/docker` |
| **BASE-07** | Backend kết nối Database thật | **PASS** | `GET http://127.0.0.1:8001/ready` -> HTTP `200` (`SELECT 1 succeeded`); unit test DB lỗi trả HTTP `503 DATABASE_UNAVAILABLE` |
| **BASE-08** | Cấu hình Alembic | **PASS** | `uv run alembic current` kết nối trực tiếp PostgreSQL `127.0.0.1:5434` (`PostgresqlImpl`), `alembic heads` rỗng (0 migration nghiệp vụ) |
| **BASE-09** | AI Service khởi chạy & `/health` | **PASS** | `GET http://127.0.0.1:8101/health` -> HTTP `200` (`SERVICE_UP`), `ruff` 0 lỗi, `pytest` `4/4 passed`, `torch==2.16.0+cpu` |
| **BASE-10** | Hành vi `MODEL_NOT_LOADED` không sinh dự đoán giả | **PASS** | `GET /ready` -> HTTP `503`; `GET /api/v1/models/status` -> HTTP `200` (`MODEL_NOT_LOADED`, `models_ready: false`); `POST /api/v1/predict` -> HTTP `503` (`MODEL_NOT_READY`) |
| **BASE-11** | Import các thư viện ML (CPU) | **PASS** | Import đủ 9 gói: `numpy 2.5.5`, `pandas 3.1.2`, `sklearn 1.10.0`, `xgboost 3.5.0`, `underthesea 9.6.0`, `torch 2.16.0+cpu`, `transformers 5.27.1`, `datasets 5.2.0`, `accelerate 1.16.0` |
| **BASE-12** | Smoke test NLP tiếng Việt (`underthesea`) | **PASS** | Chạy **100% offline** (không tải thêm asset): `"TEST ONLY : Sản_phẩm giao hàng nhanh và đóng_gói rất cẩn_thận ."` |
| **BASE-13** | Phép toán tensor PyTorch CPU | **PASS** | Nhân ma trận `2x2` trên `cpu` trả `[[19.0, 22.0], [43.0, 50.0]]` |
| **BASE-14** | Phép toán tensor PyTorch CUDA (RTX 4060) | **PASS** | `ml/.venv` với `--extra cu132`: `torch 2.16.0+cu132`, `CUDA runtime 13.2`, `torch.cuda.is_available() == True`, `NVIDIA GeForce RTX 4060 Laptop GPU (8.0 GB)`, kết quả `cuda:0` = `[[19.0, 22.0], [43.0, 50.0]]` |
| **BASE-15** | Nền tảng DVC & smoke test cô lập | **PASS** | `dvc 3.68.0`; chạy `dvc init/add/remote/push/pull` trong thư mục tạm ngoài repo phục hồi đúng tệp `TEST ONLY` (không ghi `.dvc` vào repo) |
| **BASE-16** | Smoke test MLflow tracking | **PASS** | `mlflow 3.19.0`; khởi chạy trên `127.0.0.1:5001` trong thư mục tạm (`/health` HTTP `200`), tạo experiment `rl-base-smoke-test-only`, log & đọc lại param + metric thành công rồi dọn sạch |
| **BASE-17** | Tích hợp Docker Compose | **PASS** | 4/4 container (`postgres`, `ai-service`, `backend`, `frontend`) đều `Up (healthy)`; Nginx proxy `http://127.0.0.1:5174/api/v1/system/status` -> HTTP `200` (`status: "ok"`) |
| **BASE-18** | Cô lập môi trường & runtime | **PASS** | 4 `.venv` Python `3.12.14` độc lập; Python `3.14.10` nguyên vẹn; Windows PG18 (`5432`) vẫn `Running`; 5 worktree khác sạch hoàn toàn |
| **BASE-19** | Kiểm tra tương đương CI cục bộ | **PASS** | Toàn bộ lệnh lint, typecheck, build, pytest, vitest tương đương `.github/workflows/ci.yml` đều pass (exit code `0`) |
| **BASE-20** | Tài liệu kỹ thuật & hướng dẫn cài đặt | **PASS** | Đã cập nhật `README.md` (có sửa mục Owner Worktree & lệnh clone 4 nhánh) và đủ 12 tài liệu trong `docs/` |
| **BASE-21** | Lockfiles & khả năng tái lập cài đặt sạch | **PASS** | Đủ 5 lockfile (`frontend/package-lock.json`, `backend/uv.lock`, `ai-service/uv.lock`, `ml/uv.lock`, `mlops/uv.lock`), xác minh bằng `npm ci` và `uv sync --locked` |
| **BASE-22** | Không có secrets, dataset hoặc model bị track | **PASS** | Kiểm tra `git status --porcelain -uall`: `0` tệp `.env`, `.venv`, `node_modules`, dataset hay model artifact bị lộ |
| **BASE-23** | Không thực hiện thao tác ghi Git trái phép | **PASS** | `HEAD` giữ nguyên `5076d22e...46d182`, `0` tệp staged, không tạo/xóa branch hoặc worktree |
| **BASE-24** | Giữ nguyên ranh giới nghiệp vụ | **PASS** | 0 bảng/migration nghiệp vụ, 0 trang/API nghiệp vụ, 0 dataset/checkpoint thật |
| **BASE-25** | Thực thi GitHub Actions từ xa | **PENDING POST-PUSH** | Chưa push lên GitHub theo ràng buộc Owner thực hiện Git write; chờ kiểm chứng sau khi Owner commit & push |

---

## 2. Tổng hợp số lượng Automated Tests cục bộ

- **Frontend Unit Tests (Vitest 5.1.2):** `4/4 passed` (`2` test files)
- **Frontend E2E Smoke (Playwright 1.66.1 Chromium):** `1/1 passed` (pass cả trên Vite preview lẫn Docker Nginx `http://127.0.0.1:5174`)
- **Backend Tests (Pytest 9.2.0):** `7/7 passed` (`2` test files) + `Ruff`: `0 errors`
- **AI Service Tests (Pytest 9.2.0):** `4/4 passed` (`1` test file) + `Ruff`: `0 errors`
- **ML Foundation Tests (Pytest 9.2.0):** `4/4 passed` (`1` test file) + `Ruff`: `0 errors`
- **MLOps Tests (Pytest 9.2.0):** `1/1 passed` (`1` test file) + `Ruff`: `0 errors`
- **Tổng số test tự động pass cục bộ:** **`21/21 passed`** (0 failed, 0 skipped).
