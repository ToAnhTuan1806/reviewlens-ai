# ReviewLens AI

**Customer Review Sentiment & Topic Analysis Platform**

> **Trạng thái hiện tại:** `RL-BASE` — Nền tảng kỹ thuật cơ bản (Base Project Foundation). Dự án **chưa sẵn sàng bàn giao nhóm chính thức** (bàn giao chỉ được thực hiện sau khi hoàn tất nghiệm thu `RL-F08`). Các chức năng nghiệp vụ và mô hình AI huấn luyện thật chưa được triển khai.

---

## 1. Giới thiệu dự án

**ReviewLens AI** là hệ thống Web Application tích hợp Trí tuệ Nhân tạo / Học máy (AI/ML) nhằm phân tích cảm xúc (**Sentiment Analysis**) và tự động phân loại chủ đề (**Topic Classification**) cho đánh giá sản phẩm của khách hàng.

Dự án thuộc học phần **INT14151 — Phát triển các hệ thống thông minh** (Đề tài 04 — Nhóm 09 — Giảng viên hướng dẫn: **Hà Thị Thanh**), được tổ chức theo kiến trúc **Monorepo** đơn giản, tách bạch rõ 5 phần chính:
- `frontend/`: Giao diện người dùng (React + TypeScript + Vite).
- `backend/`: Dịch vụ API chính và quản lý dữ liệu (FastAPI + SQLAlchemy + PostgreSQL).
- `ai-service/`: Dịch vụ suy luận AI độc lập (FastAPI + PyTorch CPU mặc định).
- `ml/`: Nghiên cứu, tiền xử lý, huấn luyện và đánh giá mô hình AI/ML.
- `mlops/`: Công cụ theo dõi thực nghiệm và quản lý phiên bản dữ liệu (MLflow + DVC).

---

## 2. Mục tiêu dự án

- **CLO1 (Thực nghiệm Machine Learning):** Thực nghiệm, so sánh công bằng các mô hình phân tích cảm xúc và phân loại chủ đề trên cùng quy trình tiền xử lý, bộ chỉ số đánh giá và tập chia dữ liệu (`dataset_version`, `split_id`, `random_seed`).
- **CLO2 (MLOps, CI/CD & Triển khai):** Quản lý phiên bản dữ liệu bằng DVC, theo dõi thực nghiệm bằng MLflow, đóng gói bằng Docker & Docker Compose, và kiểm thử tự động bằng GitHub Actions.

---

## 3. Phân công thành viên (Nhóm 09)

Tất cả 04 thành viên đều là **Full-stack Developer**:

| Thành viên | MSSV | Nhánh phát triển | Chức năng ứng dụng | Mô hình AI/ML | Hạ tầng / MLOps / Kiến trúc |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tô Anh Tuấn** | `B24DTCN390` | `feature/tuan` | Authentication, Users, Products | Multinomial Naive Bayes | GitHub Actions, CI/CD, Shared Architecture, API Contract, ML Pipeline |
| **Cao Chí Thiện** | `B24DTCN401` | `feature/thien` | Reviews, CSV Import, Sentiment Analysis | `FacebookAI/xlm-roberta-base` | DVC, Dataset Versioning |
| **Đỗ Đức Mạnh** | `B24DTCN365` | `feature/manh` | Topic Classification, Search, Filtering, History | XGBoost + CountVectorizer, Topic Classifier | Docker, Docker Compose |
| **Trần Thị Thu Trang** | `B24DTCN451` | `feature/trang` | Dashboard, Statistics, Model Comparison | `google-bert/bert-base-multilingual-cased` (mBERT) | MLflow, Design System, Benchmark Reporting |

---

## 4. Công nghệ nền tảng (Technology Stack đã duyệt)

| Thành phần | Công nghệ & phiên bản chuẩn |
| :--- | :--- |
| **Frontend** | Node.js `26.13.1` (LTS), npm `11.20.0`, React `19.3.1`, TypeScript `6.0.3`, Vite `8.4.6`, Tailwind CSS `4.3.5`, shadcn CLI `4.24.1`, React Router `8.5.5`, TanStack Query `5.109.0`, React Hook Form `7.94.0`, Zod `4.6.7`, Lucide React `1.96.0`, Recharts `3.11.3`, ESLint `10.17.0`, Vitest `5.1.2`, Playwright `1.66.1` |
| **Backend** | Python `3.12.x` (qua `uv`), FastAPI `0.169.1`, Uvicorn `0.58.0`, Pydantic `2.14.4`, SQLAlchemy `2.1.10` (sync), Alembic `1.20.1`, `psycopg[binary]` `3.3.11`, PyJWT `2.15.1`, `pwdlib[argon2]` `0.4.2`, HTTPX `0.29.0`, Pytest `9.2.0`, Ruff `0.17.8` |
| **Database** | PostgreSQL `18.7` trong Docker (`postgres:18.7-bookworm`, mount `/var/lib/postgresql`) |
| **AI / ML** | NumPy `2.5.5`, pandas `3.1.2`, scikit-learn `1.10.0`, XGBoost `3.5.0`, joblib `1.6.0`, underthesea `9.6.0` (`underthesea-core 3.3.3`), PyTorch `2.16.0+cpu` (mặc định) / `2.16.0+cu132` (GPU tùy chọn), Transformers `5.27.1`, Datasets `5.2.0`, Accelerate `1.16.0`, Safetensors `0.8.0`, SentencePiece `0.2.3` |
| **MLOps & CI/CD** | DVC `3.68.0`, MLflow `3.19.0`, Docker & Docker Compose, GitHub Actions (CPU-only CI) |

Chi tiết xem tại [docs/architecture/TECHNOLOGY_BASELINE.md](docs/architecture/TECHNOLOGY_BASELINE.md).

---

## 5. Cấu trúc repository

```text
reviewlens-ai/
├── frontend/               # React + TypeScript + Vite + Tailwind + shadcn/ui foundation
├── backend/                # FastAPI + SQLAlchemy + Alembic + uv.lock (môi trường Python riêng)
├── ai-service/             # Dịch vụ suy luận AI độc lập + uv.lock (CPU mặc định)
├── ml/                     # Pipeline ML, configs, contracts, tests + uv.lock (CPU/GPU tách biệt)
├── mlops/                  # DVC & MLflow + uv.lock (cô lập hoàn toàn khỏi backend/ml)
├── docs/                   # Tài liệu kiến trúc, CSDL, API, kế hoạch và QA
├── tests/                  # Kiểm thử tích hợp / fixtures dùng chung
├── .github/workflows/      # Quy trình CI tự động (ci.yml)
├── compose.yaml            # Khởi chạy toàn bộ hệ thống bằng Docker Compose
├── .env.example            # Mẫu biến môi trường cục bộ (không chứa secret thật)
├── .python-version         # Khai báo Python 3.12 thống nhất cho uv
└── README.md               # Tài liệu hướng dẫn chính
```

---

## 6. Yêu cầu cài đặt trước (Prerequisites)

Dành cho thành viên mới tiếp cận Python, Machine Learning và MLOps:

1. **Git** (`>= 2.40`) — quản lý mã nguồn.
2. **Node.js `26.x` (LTS)** và **npm** — chạy Frontend.
3. **`uv`** (trình quản lý Python & gói nhanh của Astral, đề xuất `0.12.x`) — giúp tự động tải **Python `3.12`** và tạo môi trường ảo mà **không ảnh hưởng** các bản Python khác trên máy.
4. **Docker Desktop** (kèm Docker Compose) — chạy PostgreSQL và toàn bộ dịch vụ chỉ với một lệnh, không cần tự cài PostgreSQL lên máy.
5. **GPU NVIDIA là TÙY CHỌN:** Toàn bộ dự án (web, API, inference, CI, kiểm thử ML cơ bản) đều chạy hoàn toàn bình thường trên **CPU**.
6. **AI Agents là TÙY CHỌN:** Mọi quy trình đều chạy được trực tiếp bằng terminal và IDE thông thường (như VS Code).

---

## 7. Hướng dẫn cài đặt (Dành cho mọi thành viên — CPU mặc định)

> Các script và cấu hình dự án **không phụ thuộc vào bất kỳ đường dẫn tuyệt đối nào** của máy Owner. Bạn có thể clone dự án vào bất kỳ thư mục nào trên máy mình.

### Bước 1: Tạo tệp biến môi trường cục bộ

```powershell
Copy-Item .env.example .env
```

*(Tệp `.env` đã bị `.gitignore` bỏ qua, không được commit lên Git.)*

### Bước 2: Cài Python `3.12` cô lập qua `uv`

```powershell
uv python install 3.12
```

### Bước 3: Cài đặt 4 môi trường Python độc lập & Frontend

Mỗi thư mục dùng một môi trường ảo `.venv` riêng để tránh xung đột thư viện:

```powershell
# Backend
Set-Location backend
uv sync --locked
Set-Location ..

# AI Service (CPU mặc định)
Set-Location ai-service
uv sync --locked --extra cpu
Set-Location ..

# Machine Learning (CPU mặc định — không cần GPU)
Set-Location ml
uv sync --locked --extra cpu
Set-Location ..

# MLOps (DVC & MLflow)
Set-Location mlops
uv sync --locked
Set-Location ..

# Frontend
Set-Location frontend
npm ci
Set-Location ..
```

---

## 8. Hướng dẫn chạy cục bộ (Local Development)

### Cách 1: Khởi chạy trọn bộ bằng Docker Compose (Khuyến nghị — nhanh và ít lỗi nhất)

Mặc định dự án dùng bộ cổng chuẩn nhóm (bind vào `127.0.0.1`, không đụng cổng `5432` của PostgreSQL cài sẵn trên Windows):
- Frontend: `http://127.0.0.1:5173`
- Backend API: `http://127.0.0.1:8000` (OpenAPI Docs: `http://127.0.0.1:8000/docs`)
- AI Service: `http://127.0.0.1:8100` (OpenAPI Docs: `http://127.0.0.1:8100/docs`)
- PostgreSQL 18: `127.0.0.1:5433`
- MLflow (tùy chọn): `http://127.0.0.1:5000`

```powershell
# Chạy Frontend + Backend + AI Service + PostgreSQL
docker compose up -d --build

# (Tùy chọn) Chạy kèm MLflow Tracking Server
docker compose --profile mlops up -d --build

# Xem trạng thái container
docker compose ps

# Dừng container (KHÔNG dùng -v để tránh mất dữ liệu volume)
docker compose stop
```

### Cách 2: Chạy trực tiếp trên máy (phát triển nhanh từng dịch vụ)

1. Khởi chạy riêng PostgreSQL trong Docker:
   ```powershell
   docker compose up -d postgres
   ```
2. Terminal 1 — AI Service:
   ```powershell
   Set-Location ai-service
   uv run --no-sync uvicorn app.main:app --host 127.0.0.1 --port 8100 --reload
   ```
3. Terminal 2 — Backend API:
   ```powershell
   Set-Location backend
   uv run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
   ```
4. Terminal 3 — Frontend:
   ```powershell
   Set-Location frontend
   npm run dev
   ```
5. Terminal 4 (tùy chọn) — MLflow cục bộ:
   ```powershell
   Set-Location mlops
   uv run mlflow server --backend-store-uri sqlite:///mlflow.db --default-artifact-root ./mlartifacts --host 127.0.0.1 --port 5000
   ```

---

## 9. Hướng dẫn biến môi trường (`.env`)

Xem đầy đủ mô tả tại [.env.example](.env.example). Các nhóm biến chính:
- `COMPOSE_PROJECT_NAME`: Tên cô lập network & volume Docker Compose.
- `FRONTEND_PORT`, `BACKEND_PORT`, `AI_SERVICE_PORT`, `POSTGRES_PORT`, `MLFLOW_PORT`: Có thể đổi tự do trong `.env` nếu bị trùng cổng trên máy cá nhân.
- `DATABASE_URL`: Chuỗi kết nối PostgreSQL theo chuẩn `postgresql+psycopg://...`.
- `AI_SERVICE_URL` & `AI_DEVICE`: Địa chỉ AI Service và chế độ thiết bị (`auto` | `cpu` | `cuda`).
- `MLFLOW_TRACKING_URI`: Địa chỉ MLflow server để script trong `ml/` gửi log thực nghiệm.

---

## 10. Tài liệu API & Kiến trúc

- **Swagger UI / OpenAPI (khi Backend chạy):** `http://127.0.0.1:<BACKEND_PORT>/docs` và `/openapi.json`
- **AI Service OpenAPI (khi AI Service chạy):** `http://127.0.0.1:<AI_SERVICE_PORT>/docs`
- **Tài liệu kỹ thuật trong repository:**
  - [docs/architecture/SYSTEM_ARCHITECTURE.md](docs/architecture/SYSTEM_ARCHITECTURE.md)
  - [docs/architecture/TECHNOLOGY_BASELINE.md](docs/architecture/TECHNOLOGY_BASELINE.md)
  - [docs/architecture/DEVELOPMENT_CONVENTIONS.md](docs/architecture/DEVELOPMENT_CONVENTIONS.md)
  - [docs/api/API_CONVENTIONS.md](docs/api/API_CONVENTIONS.md)
  - [docs/api/FOUNDATION_API_CONTRACT.md](docs/api/FOUNDATION_API_CONTRACT.md)
  - [docs/api/BUSINESS_API_PROPOSAL.md](docs/api/BUSINESS_API_PROPOSAL.md) *(đề xuất — chưa phê duyệt)*
  - [docs/database/DATABASE_CONVENTIONS.md](docs/database/DATABASE_CONVENTIONS.md)
  - [docs/database/ERD_PROPOSAL.md](docs/database/ERD_PROPOSAL.md) *(đề xuất — chưa phê duyệt)*
  - [docs/planning/TASK_OWNERSHIP.md](docs/planning/TASK_OWNERSHIP.md)
  - [docs/planning/TEAM_HANDOVER.md](docs/planning/TEAM_HANDOVER.md)
  - [docs/planning/FOUNDATION_STATUS.md](docs/planning/FOUNDATION_STATUS.md)
  - [docs/qa/FOUNDATION_TEST_REPORT.md](docs/qa/FOUNDATION_TEST_REPORT.md)

---

## 11. Lệnh kiểm thử (Testing Commands)

```powershell
# Frontend (typecheck, lint, unit tests, build, E2E smoke)
Set-Location frontend
npm run typecheck
npm run lint
npm test
npm run build
npm run test:e2e

# Backend
Set-Location backend
uv run ruff check .
uv run pytest -v

# AI Service
Set-Location ai-service
uv run --no-sync ruff check .
uv run --no-sync pytest -v

# ML Foundation
Set-Location ml
uv run --no-sync ruff check .
uv run --no-sync pytest -v

# MLOps
Set-Location mlops
uv run ruff check .
uv run pytest -v
```

---

## 12. Thiết lập CPU / GPU (Tùy chọn)

- **Mặc định (CPU — dành cho mọi thành viên & CI):** Dùng `--extra cpu` trong `ml/` và `ai-service/`. Không cần GPU NVIDIA hay CUDA Toolkit.
- **Tùy chọn GPU NVIDIA (chỉ dành cho máy có card NVIDIA RTX và driver ≥ `580` khi huấn luyện XLM-RoBERTa / mBERT):**
  ```powershell
  Set-Location ml
  uv sync --locked --extra cu132
  uv run --no-sync python -c "import torch; print(torch.__version__, torch.version.cuda, torch.cuda.is_available())"
  ```
- **Lưu ý:** Không cần tự cài CUDA Toolkit (`nvcc`); wheel PyTorch `2.16.0+cu132` đã đóng gói sẵn CUDA runtime. Luôn dùng `uv run --no-sync` khi chạy lệnh trong `ml/` và `ai-service/` để không vô tình ghi đè extra PyTorch (`cpu`/`cu132`) đã cài. Nếu cài thêm công cụ phân tích notebook (tùy chọn): `uv sync --locked --extra cpu --extra research`.

---

## 13. Quy trình Git

### 13.1. Luồng nhánh chung của nhóm

```text
feature/*  --->  dev  --->  main
```

- `main`: Nhánh ổn định đã qua kiểm duyệt.
- `dev`: Nhánh tích hợp chung của 4 thành viên.
- Mỗi thành viên chỉ phát triển trên nhánh được phân công và tạo Pull Request vào `dev`.

### 13.2. Hướng dẫn clone cho từng thành viên (Không cần Git Worktree)

Thành viên chỉ cần clone repository vào **bất kỳ thư mục nào** trên máy cá nhân rồi checkout đúng nhánh của mình:

```powershell
# Tô Anh Tuấn — feature/tuan
git clone -b feature/tuan https://github.com/ToAnhTuan1806/reviewlens-ai.git

# Cao Chí Thiện — feature/thien
git clone -b feature/thien https://github.com/ToAnhTuan1806/reviewlens-ai.git

# Đỗ Đức Mạnh — feature/manh
git clone -b feature/manh https://github.com/ToAnhTuan1806/reviewlens-ai.git

# Trần Thị Thu Trang — feature/trang
git clone -b feature/trang https://github.com/ToAnhTuan1806/reviewlens-ai.git
```

### 13.3. Git Worktree — Môi trường cục bộ của Owner

> **Lưu ý quan trọng:** Cấu trúc Git Worktree dưới `F:\PTIT_AI_PROJECT` là **môi trường cục bộ riêng của Owner (Tô Anh Tuấn)** nhằm quản lý song song nhiều nhánh trên cùng một máy. **Các thành viên khác không cần thiết lập Git Worktree** và có thể clone repository ở bất kỳ đâu.

| Đường dẫn cục bộ của Owner | Nhánh | Compose Project | Cổng (FE / BE / AI / PG / MLflow) |
| :--- | :--- | :--- | :--- |
| `F:\PTIT_AI_PROJECT\reviewlens-ai` | `main` | — | — |
| `F:\PTIT_AI_PROJECT\integration` | `dev` | `reviewlens-dev` | `5173 / 8000 / 8100 / 5433 / 5000` |
| `F:\PTIT_AI_PROJECT\tuan` | `feature/tuan` | `reviewlens-tuan` | `5174 / 8001 / 8101 / 5434 / 5001` |
| `F:\PTIT_AI_PROJECT\thien` | `feature/thien` | `reviewlens-thien` | `5175 / 8002 / 8102 / 5436 / 5002` |
| `F:\PTIT_AI_PROJECT\manh` | `feature/manh` | `reviewlens-manh` | `5176 / 8003 / 8103 / 5437 / 5003` |
| `F:\PTIT_AI_PROJECT\trang` | `feature/trang` | `reviewlens-trang` | `5177 / 8004 / 8104 / 5438 / 5004` |

---

## 14. Xử lý sự cố thường gặp (Troubleshooting)

1. **Lỗi trùng cổng `5432` trên Windows:** Không dùng cổng `5432` cho Docker PostgreSQL (thường bị PostgreSQL cài sẵn trên Windows chiếm). Mặc định dự án dùng `5433`; nếu vẫn trùng, đổi `POSTGRES_PORT` trong `.env`.
2. **PostgreSQL 18 container không khởi động:** Đảm bảo trong `compose.yaml` mount volume vào `/var/lib/postgresql` (không dùng đường dẫn cũ `/var/lib/postgresql/data`).
3. **Trang System Status báo `MODEL_NOT_LOADED`:** Đây là trạng thái đúng ở `RL-BASE` vì chưa có mô hình nào được huấn luyện. AI Service trả HTTP `503` (`MODEL_NOT_READY`) cho yêu cầu dự đoán và không tạo kết quả giả.
4. **Cảnh báo `uv` hardlink trên Windows (khác ổ đĩa cache C: và mã nguồn F:):** Đây chỉ là cảnh báo bình thường, không ảnh hưởng chức năng; có thể đặt `$env:UV_LINK_MODE = "copy"`.
5. **Lỗi Playwright thiếu trình duyệt:** Chạy `npx playwright install chromium` trong thư mục `frontend/`.

---

## 15. Giới hạn hiện tại của dự án (RL-BASE)

- Chưa triển khai các trang và API nghiệp vụ (Auth, Users, Products, Reviews, CSV Import, Sentiment, Topics, History, Dashboard, Model Comparison).
- Chưa tạo bảng dữ liệu nghiệp vụ và chưa có Alembic migration nghiệp vụ.
- Chưa chọn/tải dataset thật, chưa khởi tạo DVC remote thật, chưa tải pretrained checkpoint và chưa huấn luyện mô hình AI nào.
- Giao diện hiện tại chỉ là khung trung tính tạm thời; Design System chính thức do Trần Thị Thu Trang phụ trách.
- Bàn giao chính thức cho cả 4 thành viên chỉ được kích hoạt sau bước nghiệm thu `RL-F08`.
