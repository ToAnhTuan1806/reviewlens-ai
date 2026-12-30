# Hướng dẫn bàn giao nhóm — ReviewLens AI

> **Trạng thái bàn giao:** **`PENDING OWNER MERGE AND BRANCH SYNCHRONIZATION`**
> Nền tảng kỹ thuật đã được xác minh tích hợp ở `RL-F08` trên nhánh `dev`. Bàn giao chính thức chỉ hoàn tất sau khi Owner merge vào `main`, đồng bộ các nhánh `feature/*` và xác nhận quyền truy cập của 4 thành viên.

---

## 1. Nguyên tắc làm việc cho mọi thành viên

- **Mỗi thành viên clone nhánh cá nhân của mình** (`feature/tuan`, `feature/thien`, `feature/manh`, `feature/trang`).
- **Không yêu cầu Git Worktree:** Cấu trúc worktree dưới `F:\PTIT_AI_PROJECT` chỉ là môi trường cục bộ riêng của Owner.
- **Không phụ thuộc đường dẫn máy Owner:** Thành viên có thể clone và đặt project ở bất kỳ ổ đĩa hoặc thư mục nào.
- **Không bắt buộc có GPU NVIDIA:** Toàn bộ web, API, suy luận AI, kiểm thử và pipeline ML cơ bản đều chạy ổn định trên **CPU**.
- **Không bắt buộc sử dụng AI Agent:** Mọi thao tác cài đặt, chạy và kiểm thử đều thực hiện trực tiếp bằng terminal và IDE thông thường (như VS Code).

---

## 2. Phân công 4 Full-stack Developer (giữ nguyên)

| Thành viên | MSSV | Nhánh cá nhân | Phạm vi chính |
| :--- | :--- | :--- | :--- |
| **Tô Anh Tuấn** | `B24DTCN390` | `feature/tuan` | Authentication, Users, Products; Multinomial Naive Bayes; GitHub Actions CI/CD, Shared Architecture, API Contract, Shared ML Pipeline |
| **Cao Chí Thiện** | `B24DTCN401` | `feature/thien` | Reviews, CSV Import, Sentiment Analysis; `FacebookAI/xlm-roberta-base`; DVC & Dataset Versioning |
| **Đỗ Đức Mạnh** | `B24DTCN365` | `feature/manh` | Topic Classification, Search, Filtering, History; XGBoost + CountVectorizer, Topic Classifier; Docker & Docker Compose |
| **Trần Thị Thu Trang** | `B24DTCN451` | `feature/trang` | Dashboard, Statistics, Model Comparison; `google-bert/bert-base-multilingual-cased` (mBERT); MLflow, Design System, Benchmark Reporting |

---

## 3. Hướng dẫn cài đặt nhanh (Docker & CPU Setup)

### Bước 1: Clone đúng nhánh cá nhân & tạo `.env`

```powershell
# Thay <branch> bằng nhánh của bạn: feature/tuan | feature/thien | feature/manh | feature/trang
git clone -b <branch> https://github.com/ToAnhTuan1806/reviewlens-ai.git
Set-Location reviewlens-ai
Copy-Item .env.example .env
```

### Bước 2: Chạy trọn bộ bằng Docker Compose (khuyến nghị)

```powershell
docker compose up -d --build
# (Tùy chọn) Bật kèm MLflow Tracking Server trên 127.0.0.1:5000:
# docker compose --profile mlops up -d --build
```

Mở `http://127.0.0.1:5173` để kiểm tra trang System Status (`CONNECTED`, `READY`, `SERVICE_UP`, `MODEL_NOT_LOADED`).

### Bước 3: Thiết lập môi trường CPU cục bộ (khi phát triển/chạy test trực tiếp)

```powershell
uv python install 3.12

Set-Location backend;    uv sync --locked;             Set-Location ..
Set-Location ai-service; uv sync --locked --extra cpu; Set-Location ..
Set-Location ml;         uv sync --locked --extra cpu; Set-Location ..
Set-Location mlops;      uv sync --locked;             Set-Location ..
Set-Location frontend;   npm ci;                       Set-Location ..
```

> **Lưu ý quan trọng:** Trong `ai-service/` và `ml/`, luôn dùng **`uv run --no-sync ...`** (ví dụ `uv run --no-sync pytest -v`, `uv run --no-sync uvicorn app.main:app --host 127.0.0.1 --port 8100 --reload`) để không vô tình ghi đè extra PyTorch (`cpu`/`cu132`) đã cài.

---

## 4. Quy trình Commit, Push và Pull Request

1. Trước khi bắt đầu task mới, cập nhật nhánh cá nhân từ `dev`.
2. Chỉ chỉnh sửa trong phạm vi module được phân công; không sửa tệp nền tảng dùng chung (`compose.yaml`, `.github/workflows/ci.yml`, `backend/app/main.py`, `backend/app/db/*`, `frontend/src/app/*`) nếu chưa thống nhất với Tuấn.
3. Chạy lint và test cục bộ cho module mình thay đổi (xem mục 11 trong `README.md`).
4. Commit rõ ràng, push lên nhánh cá nhân và tạo **Pull Request vào `dev`** (không push trực tiếp vào `main`):
   ```powershell
   git status
   git add <cac-file-da-sua>
   git commit -m "feat(<module>): <mo-ta-ngan>"
   git push origin <branch>
   ```
5. Đợi GitHub Actions CI (`5/5 jobs`) đạt xanh và có review trước khi merge vào `dev`.

---

## 5. Điểm cần cả nhóm thống nhất trước khi triển khai tính năng phụ thuộc nhau

Trước khi tạo bảng CSDL, migration nghiệp vụ, endpoint nghiệp vụ hoặc chạy thực nghiệm so sánh mô hình, cả 4 thành viên **bắt buộc rà soát và chốt chung**:
- **ERD:** [docs/database/ERD_PROPOSAL.md](../database/ERD_PROPOSAL.md) (khóa chính, quan hệ giữa `products`, `reviews`, `import_jobs`, `review_analyses`, `model_benchmarks`).
- **Business API Contract:** [docs/api/BUSINESS_API_PROPOSAL.md](../api/BUSINESS_API_PROPOSAL.md) (endpoint nghiệp vụ và payload nội bộ `backend` ↔ `ai-service`).
- **Dataset & Taxonomy:** Nguồn dataset chung, `dataset_version`, `split_id`, bộ nhãn cảm xúc (`negative` / `neutral` / `positive`) và danh sách nhãn chủ đề chuẩn.

---

## 6. Hạng mục chờ Owner hoàn tất

- Commit & push bản vá tài liệu `RL-BASE-FINAL-FIX` lên `feature/tuan` và merge vào `dev`.
- Merge `dev` → `main` sau khi chấp nhận kết quả `RL-F08`.
- Đồng bộ `dev` sang `feature/thien`, `feature/manh`, `feature/trang` và xác nhận quyền collaborator trên GitHub cho cả nhóm.
