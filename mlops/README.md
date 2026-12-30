# ReviewLens AI — MLOps Foundation (`mlops/`)

Thư mục `mlops/` cung cấp môi trường Python `3.12` cô lập (`mlops/.venv`) chứa **DVC `3.68.0`** và **MLflow `3.19.0`**, tách biệt khỏi `backend/`, `ai-service/` và `ml/` nhằm tránh xung đột phụ thuộc (Flask, Celery, Alembic, Docker SDK).

---

## 1. Cài đặt môi trường `mlops`

```powershell
Set-Location mlops
uv sync --locked
```

---

## 2. DVC — Chiến lược quản lý phiên bản Dataset (Local-first)

### 2.1. Quy ước dữ liệu & Data Provenance
- Toàn bộ dữ liệu thật đặt trong `ml/data/raw/`, `ml/data/processed/`, `ml/data/splits/`.
- Mọi thay đổi dataset phải ghi rõ nguồn gốc (provenance): nguồn dữ liệu, ngày thu thập/cập nhật, số lượng mẫu, quy tắc gán nhãn, `dataset_version` và `split_id`.
- Không commit file dữ liệu nặng lên Git; chỉ commit file metadata `*.dvc`, `dvc.yaml`, `dvc.lock`, `.dvc/config`, `.dvcignore`.

### 2.2. Khởi tạo DVC trong repository (Owner thực hiện trước commit nếu chốt dùng DVC ngay)

> **Lưu ý:** Lệnh `dvc init` tự động ghi vào `.dvc/` và stage tệp trên Git, do đó **không** được Agent chạy trực tiếp trong `RL-BASE`. Owner chạy lệnh sau tại thư mục gốc repository:

```powershell
Set-Location <repository-root>
.\mlops\.venv\Scripts\dvc.exe init
```

### 2.3. Quy trình theo dõi dataset (sau khi có dataset thật & DVC đã init)

```powershell
# 1. Cấu hình remote cục bộ (hoặc shared folder / storage nhóm chọn sau)
# Tham khảo cấu hình mẫu tại mlops/dvc.remote.example.ini
.\mlops\.venv\Scripts\dvc.exe remote add -d local_storage <duong-dan-luu-tru-ben-ngoai-repo>

# 2. Theo dõi thư mục hoặc tệp dataset
.\mlops\.venv\Scripts\dvc.exe add ml/data/raw/<dataset_file>.csv

# 3. Đẩy dữ liệu sang DVC remote và chỉ commit file .dvc lên Git
.\mlops\.venv\Scripts\dvc.exe push
git add ml/data/raw/<dataset_file>.csv.dvc ml/data/raw/.gitignore
git commit -m "data: track dataset version v1"
```

---

## 3. MLflow — Local-first Experiment Tracking

### 3.1. Kiến trúc lưu trữ cục bộ
- **Backend Store:** SQLite (`sqlite:///mlflow.db`) — không cần thêm database server riêng.
- **Artifact Store:** Thư mục cục bộ (`./mlartifacts`).
- **Bind Address:** `127.0.0.1` (cổng mặc định nhóm `5000`; worktree `tuan` dùng `5001`).
- Không commit `mlflow.db`, `mlruns/` hoặc `mlartifacts/` lên Git (đã chặn trong `.gitignore`).

### 3.2. Khởi chạy MLflow Tracking Server cục bộ

```powershell
Set-Location mlops
uv run mlflow server `
  --backend-store-uri sqlite:///mlflow.db `
  --default-artifact-root ./mlartifacts `
  --host 127.0.0.1 `
  --port 5000
```

*(Trên worktree `tuan` của Owner, đổi `--port 5001`.)*

### 3.3. Kết nối từ môi trường huấn luyện (`ml/.venv`)

Trong `ml/.venv` đã cài sẵn `mlflow-skinny==3.19.0`. Script huấn luyện chỉ cần thiết lập biến môi trường `MLFLOW_TRACKING_URI=http://127.0.0.1:5000` (hoặc truyền trong YAML config) và gọi `mlflow.set_tracking_uri(...)` trước khi `mlflow.start_run()`.
