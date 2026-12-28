# ML Dataset Directory & Interface Specification

> **Trạng thái (RL-BASE):** Chưa chọn dataset chính thức và chưa tải bất kỳ dữ liệu thật nào.

## 1. Quy ước thư mục

```text
ml/data/
├── raw/        # Dữ liệu gốc chưa xử lý (quản lý phiên bản bằng DVC, KHÔNG commit file nặng)
├── processed/  # Dữ liệu đã làm sạch và chuẩn hóa schema (quản lý bằng DVC)
└── splits/     # Tập train / validation / test cố định có split_id (quản lý bằng DVC)
```

## 2. Dataset Interface Specification (Đề xuất cho nhóm thống nhất)

Mỗi bản ghi đánh giá sau tiền xử lý nên tuân thủ schema tối thiểu (định nghĩa tại `ml/src/common/contracts.py`):

| Cột | Kiểu | Bắt buộc | Mô tả |
| :--- | :--- | :---: | :--- |
| `review_id` | `string` | Có | Mã định danh duy nhất của đánh giá |
| `review_text` | `string` | Có | Nội dung văn bản đánh giá sản phẩm |
| `sentiment_label` | `string` | Có (train/eval) | Nhãn cảm xúc đề xuất: `negative`, `neutral`, `positive` |
| `topic_label` | `string` | Tùy bài toán | Nhãn chủ đề (taxonomy sẽ được nhóm chốt trước thực nghiệm) |
| `rating` | `int` (1–5) | Không | Số sao gốc nếu dataset có |
| `source` | `string` | Không | Nguồn gốc dữ liệu (phục vụ data provenance) |

## 3. Quy tắc dữ liệu & Git/DVC

- Mọi tệp dữ liệu (`.csv`, `.parquet`, `.jsonl`, `.zip`...) trong `ml/data/` đã bị loại trừ khỏi Git qua `.gitignore`.
- Chỉ commit tệp metadata `.dvc`, `dvc.yaml`, `dvc.lock` và tài liệu hướng dẫn.
- Toàn bộ nhóm phải dùng chung cùng một `dataset_version` và `split_id` khi so sánh mô hình (CLO1).
