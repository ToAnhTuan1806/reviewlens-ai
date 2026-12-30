# ML Training Modules Guide

> **Trạng thái (RL-BASE):** Chỉ khởi tạo khung thư mục theo phân công; chưa triển khai mã huấn luyện và chưa tải checkpoint mô hình pretrained.

## Phân công thư mục huấn luyện

| Thư mục | Thành viên phụ trách | Mô hình / Nhiệm vụ |
| :--- | :--- | :--- |
| `naive_bayes/` | Tô Anh Tuấn (`B24DTCN390`) | Multinomial Naive Bayes |
| `xlm_roberta/` | Cao Chí Thiện (`B24DTCN401`) | `FacebookAI/xlm-roberta-base` (Sentiment) |
| `xgboost/` | Đỗ Đức Mạnh (`B24DTCN365`) | XGBoost + CountVectorizer |
| `topic_classifier/` | Đỗ Đức Mạnh (`B24DTCN365`) | Topic Classifier |
| `mbert/` | Trần Thị Thu Trang (`B24DTCN451`) | `google-bert/bert-base-multilingual-cased` (Sentiment — KHÔNG thay bằng PhoBERT) |

## Yêu cầu chung cho mọi script huấn luyện (khi triển khai ở pha tiếp theo)

1. Đọc cấu hình từ YAML trong `ml/configs/` (mẫu: `ml/configs/experiment.example.yaml`).
2. Cố định `random_seed`, ghi nhận `dataset_version`, `split_id`, `model_version`, cấu hình huấn luyện và metadata phần cứng/runtime.
3. Đánh giá bằng hàm dùng chung `src.evaluation.metrics.compute_classification_metrics` (Accuracy, Macro Precision, Macro Recall, Macro F1, Weighted F1, Confusion Matrix).
4. Ghi log tham số, chỉ số và artifact vào MLflow (`MLFLOW_TRACKING_URI`).
5. Không đưa kết quả smoke-test hay dữ liệu giả vào bảng benchmark.
