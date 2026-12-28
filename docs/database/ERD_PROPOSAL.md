# Đề xuất Lược đồ Thực thể - Liên kết (ERD Proposal)

> **TRẠNG THÁI: PROPOSAL (ĐỀ XUẤT — CHƯA PHÊ DUYỆT)**
> Tài liệu này chỉ dùng để 4 thành viên rà soát và thống nhất thiết kế ở pha tiếp theo. **Chưa tạo bảng hay Alembic migration nào trong `RL-BASE`.**

## 1. Các thực thể nghiệp vụ dự kiến

```text
users (Tuấn)
  ├── 1:N -> products (Tuấn)
  ├── 1:N -> import_jobs (Thiện)
  └── 1:N -> analysis_runs / history (Mạnh)

products (Tuấn)
  └── 1:N -> reviews (Thiện)

import_jobs (Thiện)
  └── 1:N -> reviews (Thiện)

reviews (Thiện)
  └── 1:N -> review_analyses (Thiện + Mạnh)

model_registry_records / benchmark_runs (Trang)
  └── 1:N -> review_analyses (tham chiếu model_version đã dùng để suy luận)
```

## 2. Tóm tắt bảng đề xuất & phụ trách

| Bảng đề xuất | Phụ trách chính | Cột cốt lõi dự kiến |
| :--- | :--- | :--- |
| `users` | Tô Anh Tuấn | `id`, `email` (unique), `password_hash` (Argon2id), `full_name`, `role`, `is_active`, `created_at`, `updated_at` |
| `products` | Tô Anh Tuấn | `id`, `sku` (unique), `name`, `category`, `description`, `created_by`, `created_at`, `updated_at` |
| `import_jobs` | Cao Chí Thiện | `id`, `product_id`, `uploaded_by`, `filename`, `total_rows`, `processed_rows`, `failed_rows`, `status`, `created_at` |
| `reviews` | Cao Chí Thiện | `id`, `product_id`, `import_job_id`, `author_name`, `rating`, `content`, `reviewed_at`, `created_at` |
| `review_analyses` | Cao Chí Thiện & Đỗ Đức Mạnh | `id`, `review_id`, `sentiment_label`, `sentiment_score`, `sentiment_model_version`, `topic_label`, `topic_score`, `topic_model_version`, `analyzed_by`, `analyzed_at` |
| `model_benchmarks` | Trần Thị Thu Trang | `id`, `model_name`, `model_version`, `task`, `dataset_version`, `split_id`, `accuracy`, `macro_f1`, `weighted_f1`, `mlflow_run_id`, `recorded_at` |

## 3. Các điểm cần nhóm chốt trước khi tạo migration đầu tiên

1. Kiểu khóa chính: `BIGSERIAL` hay `UUID`.
2. Bộ nhãn `sentiment_label` (đề xuất: `negative`, `neutral`, `positive`) và danh sách `topic_label` chuẩn.
3. Quan hệ giữa một `review` và nhiều lần phân tích bằng các `model_version` khác nhau (để phục vụ Model Comparison & History).
