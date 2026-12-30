# Technology Baseline — ReviewLens AI (Đã phê duyệt RL-F03)

Tài liệu này khóa danh sách công nghệ và phiên bản mục tiêu đã được Owner phê duyệt từ `RL-F03` và triển khai trong `RL-BASE`. Không tự ý nâng/hạ phiên bản trực tiếp khi chưa thống nhất nhóm.

## 1. Runtime

| Công cụ | Phiên bản baseline | Ghi chú |
| :--- | :--- | :--- |
| Node.js | `26.13.1` (Active LTS) | `engines.node >= 22.22.0` |
| npm | `11.20.0` | Lockfile: `frontend/package-lock.json` (`npm ci`) |
| Python | `3.12.x` (cài thực tế: `3.12.14`) | Cài cô lập qua `uv`, không sửa Python hệ thống |
| `uv` | `0.12.18` | Lockfile độc lập cho 4 miền Python |
| Docker / Compose | `29.10.2` / `v5.8.1` | Official `postgres:18.7-bookworm`, `python:3.12-slim`, `node:26-bookworm-slim` |

## 2. Frontend (`frontend/package.json`)

- **Runtime dependencies:** `react@19.3.1`, `react-dom@19.3.1`, `react-is@19.3.1`, `react-router@8.5.5`, `@tanstack/react-query@5.109.0`, `react-hook-form@7.94.0`, `@hookform/resolvers@7.0.36`, `zod@4.6.7`, `lucide-react@1.96.0`, `recharts@3.11.3`, `clsx`, `tailwind-merge`, `class-variance-authority`.
- **Dev dependencies:** `typescript@6.0.3` *(không nâng 7.x do ràng buộc `typescript-eslint@8.77.0` `<6.1.0`)*, `vite@8.4.6`, `@vitejs/plugin-react@6.4.0`, `tailwindcss@4.3.5`, `@tailwindcss/vite@4.3.5`, `eslint@10.17.0`, `@eslint/js@10.0.1`, `typescript-eslint@8.77.0`, `eslint-plugin-react-hooks@7.1.1`, `vitest@5.1.2`, `@playwright/test@1.66.1`, `@types/react@19.3.4`, `@types/react-dom@19.3.0`, `@types/node@26.6.12`, `jsdom`, `globals`.
- **CLI Tool:** `shadcn@4.24.1` (chạy qua `npx shadcn@4.24.1`).

## 3. Backend (`backend/pyproject.toml`)

- **Dependencies:** `fastapi==0.169.1`, `uvicorn[standard]==0.58.0`, `pydantic==2.14.4`, `pydantic-settings==2.16.4`, `sqlalchemy==2.1.10`, `alembic==1.20.1`, `psycopg[binary]==3.3.11`, `PyJWT==2.15.1`, `pwdlib[argon2]==0.4.2`, `argon2-cffi==25.1.0`, `httpx==0.29.0`.
- **Dev:** `pytest==9.2.0`, `ruff==0.17.8`.

## 4. AI Service (`ai-service/pyproject.toml`)

- **Dependencies:** `fastapi==0.169.1`, `uvicorn[standard]==0.58.0`, `pydantic==2.14.4`, `pydantic-settings==2.16.4`, `httpx==0.29.0`.
- **Mutually exclusive extras:** `cpu` (`torch==2.16.0+cpu`, index `https://download.pytorch.org/whl/cpu`) | `cu132` (`torch==2.16.0+cu132`, index `https://download.pytorch.org/whl/cu132`).
- **Dev:** `pytest==9.2.0`, `ruff==0.17.8`.

## 5. Machine Learning (`ml/pyproject.toml`)

- **Classical ML & DL:** `numpy==2.5.5`, `pandas==3.1.2`, `scikit-learn==1.10.0`, `xgboost==3.5.0`, `joblib==1.6.0`, `underthesea==9.6.0`, `underthesea-core==3.3.3`, `transformers==5.27.1`, `datasets==5.2.0`, `accelerate==1.16.0`, `safetensors==0.8.0`, `sentencepiece==0.2.3`, `mlflow-skinny==3.19.0`.
- **Mutually exclusive extras:** `cpu` (`torch==2.16.0+cpu`) | `cu132` (`torch==2.16.0+cu132`).
- **Optional `research` extra:** `jupyterlab==4.7.0`, `matplotlib==3.11.2`, `seaborn==0.13.2`.

## 6. MLOps (`mlops/pyproject.toml`)

- **Dependencies:** `dvc==3.68.0`, `mlflow==3.19.0`.
- **Dev:** `pytest==9.2.0`, `ruff==0.17.8`.

## 7. Model Candidates đã chốt theo phân công

- **Tuấn:** Multinomial Naive Bayes (`scikit-learn`).
- **Thiện:** `FacebookAI/xlm-roberta-base` (MIT).
- **Mạnh:** XGBoost + CountVectorizer & Topic Classifier.
- **Trang:** `google-bert/bert-base-multilingual-cased` (Apache-2.0 — **không** thay bằng PhoBERT).
