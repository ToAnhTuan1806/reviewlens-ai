# Đề xuất Business API Contract (Proposal)

> **TRẠNG THÁI: PROPOSAL (ĐỀ XUẤT — CHƯA PHÊ DUYỆT)**
> Các endpoint dưới đây là bản đề xuất để 4 thành viên rà soát trước khi bước vào pha phát triển tính năng. **Chưa có endpoint nào trong danh sách này được triển khai ở `RL-BASE`.**

## 1. Authentication, Users & Products — Tô Anh Tuấn (`feature/tuan`)
- `POST /api/v1/auth/register` — Đăng ký tài khoản mới (hash Argon2id).
- `POST /api/v1/auth/login` — Đăng nhập, cấp JWT access token.
- `GET /api/v1/auth/me` — Thông tin người dùng hiện tại.
- `GET /api/v1/users`, `PATCH /api/v1/users/{user_id}` — Quản lý người dùng.
- `GET/POST /api/v1/products`, `GET/PATCH/DELETE /api/v1/products/{product_id}` — CRUD sản phẩm.

## 2. Reviews, CSV Import & Sentiment — Cao Chí Thiện (`feature/thien`)
- `GET/POST /api/v1/products/{product_id}/reviews` — Quản lý đánh giá theo sản phẩm.
- `POST /api/v1/imports/csv` — Tải lên và nhập hàng loạt đánh giá từ CSV.
- `GET /api/v1/imports/{job_id}` — Theo dõi tiến trình import CSV.
- `POST /api/v1/sentiment/analyze` — Gọi AI Service phân tích cảm xúc đánh giá (hỗ trợ chọn mô hình).

## 3. Topic Classification, Search & History — Đỗ Đức Mạnh (`feature/manh`)
- `POST /api/v1/topics/classify` — Gọi AI Service phân loại chủ đề đánh giá.
- `GET /api/v1/reviews/search` — Tìm kiếm và lọc đánh giá theo từ khóa, sản phẩm, cảm xúc, chủ đề, thời gian.
- `GET /api/v1/history` — Xem lịch sử các lần phân tích đã lưu.

## 4. Dashboard, Statistics & Model Comparison — Trần Thị Thu Trang (`feature/trang`)
- `GET /api/v1/dashboard/summary` — Thống kê tổng quan (tổng đánh giá, tỷ lệ cảm xúc, phân bố chủ đề).
- `GET /api/v1/statistics/trends` — Xu hướng cảm xúc/chủ đề theo thời gian & sản phẩm.
- `GET /api/v1/benchmarks/models` — Bảng so sánh hiệu năng giữa Naive Bayes, XGBoost, XLM-RoBERTa-base và mBERT (đọc từ dữ liệu thực nghiệm thật).

## 5. Internal AI Service Contract (Đề xuất)
- `POST /api/v1/inference/sentiment` — Nhận văn bản + `model_name`, trả nhãn cảm xúc + xác suất từ model thật.
- `POST /api/v1/inference/topic` — Nhận văn bản + `model_name`, trả chủ đề + xác suất từ model thật.
