# Quy ước phát triển — ReviewLens AI

## 1. Quy tắc sở hữu tệp dùng chung (Shared Files)

Tránh để nhiều thành viên tự ý chỉnh sửa cùng lúc các tệp lõi sau (mọi thay đổi phải thống nhất qua PR vào `dev` và có review của Tuấn/Owner):
- Root configs: `.gitignore`, `.gitattributes`, `.python-version`, `.env.example`, `compose.yaml`, `.github/workflows/ci.yml`.
- Shared Frontend: `frontend/package.json`, `frontend/package-lock.json`, `frontend/vite.config.ts`, `frontend/src/app/*`, `frontend/src/services/apiClient.ts`.
- Shared Backend: `backend/pyproject.toml`, `backend/uv.lock`, `backend/app/main.py`, `backend/app/core/*`, `backend/app/db/*`, `backend/alembic/*`.
- Shared AI/ML: `ai-service/app/main.py`, `ai-service/app/services/model_registry.py`, `ml/src/common/*`, `ml/src/evaluation/metrics.py`.

## 2. Quy ước ranh giới module

- Mỗi thành viên phát triển tính năng trong đúng thư mục module đã tạo sẵn tại `frontend/src/features/<module>/`, `backend/app/modules/<module>/`, và `ml/src/training/<model>/`.
- Không hardcode cổng `localhost` hay đường dẫn tuyệt đối (như `F:\PTIT_AI_PROJECT\...`) trong mã nguồn hoặc script.
- Frontend luôn dùng đường dẫn API tương đối (`/api/...`).

## 3. Quy ước chất lượng mã nguồn

- **Python:** Tuân thủ `ruff check .` (line length 100, Python 3.12), viết unit test bằng `pytest`.
- **TypeScript / React:** Tuân thủ `npm run typecheck`, `npm run lint`, `npm test`, `npm run build`.
- **Git commit:** Rõ ràng theo ngữ cảnh (`feat(auth): ...`, `fix(ml): ...`, `docs(api): ...`); không bao giờ commit `.env`, `.venv/`, `node_modules/`, dataset nặng hoặc trọng số mô hình.

## 4. Quy ước thực nghiệm ML & Artifact

- Mọi thí nghiệm so sánh phải dùng chung hàm đánh giá `ml/src/evaluation/metrics.py` và lưu đủ: `accuracy`, `precision_macro`, `recall_macro`, `macro_f1`, `weighted_f1`, `confusion_matrix`, `dataset_version`, `split_id`, `model_version`, `random_seed`, cấu hình huấn luyện và metadata phần cứng.
- Không bao giờ sinh kết quả dự đoán giả hoặc ghi số liệu smoke-test vào báo cáo benchmark.
