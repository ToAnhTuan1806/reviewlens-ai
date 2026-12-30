# Phân công quyền sở hữu nhiệm vụ — ReviewLens AI

## 1. Bảng phân công chính thức (4 Full-stack Developers)

| Thành viên | MSSV | Nhánh Git | Frontend (`frontend/src/features/`) | Backend (`backend/app/modules/`) | ML (`ml/src/training/`) | Hạ tầng & MLOps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Tô Anh Tuấn** | `B24DTCN390` | `feature/tuan` | `auth/`, `users/`, `products/` | `auth/`, `users/`, `products/` | `naive_bayes/` | GitHub Actions CI/CD, Shared Architecture, API Contract, Shared ML Pipeline |
| **Cao Chí Thiện** | `B24DTCN401` | `feature/thien` | `reviews/`, `sentiment/` | `reviews/`, `imports/`, `sentiment/` | `xlm_roberta/` (`FacebookAI/xlm-roberta-base`) | DVC, Dataset Versioning |
| **Đỗ Đức Mạnh** | `B24DTCN365` | `feature/manh` | `topics/`, `history/` | `topics/`, `history/` | `xgboost/`, `topic_classifier/` | Docker, Docker Compose |
| **Trần Thị Thu Trang** | `B24DTCN451` | `feature/trang` | `dashboard/`, `benchmarks/` | `dashboard/`, `benchmarks/` | `mbert/` (`google-bert/bert-base-multilingual-cased`) | MLflow, Design System, Benchmark Reporting |

## 2. Phụ thuộc tích hợp (Integration Dependencies)

1. **Pha 1 (Tuấn + Thiện):** Chốt ERD (`docs/database/ERD_PROPOSAL.md`) -> Tuấn tạo migration `users`/`products` trước -> Thiện tạo migration `reviews`/`import_jobs` tham chiếu `products` và chốt bộ dataset chung qua DVC (`dataset_version`, `split_id`).
2. **Pha 2 (Song song 4 thành viên):**
   - Tuấn hoàn thiện Auth + Products + Multinomial Naive Bayes.
   - Thiện hoàn thiện Reviews + CSV Import + XLM-RoBERTa-base.
   - Mạnh hoàn thiện Topic Classification + Search/Filter + History + XGBoost + Topic Classifier + tối ưu Docker Compose.
   - Trang hoàn thiện Design System (`frontend/src/styles/` & `components/ui/`) + Dashboard + Model Comparison + mBERT + MLflow benchmark report.
3. **Pha 3 (Tích hợp trên `dev`):** Gắn model artifact thật vào `ai-service/`, kết nối Frontend với toàn bộ API và chạy E2E trên `dev` trước khi merge vào `main`.
