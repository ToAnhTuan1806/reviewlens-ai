# ML Model Artifacts Specification

> **Trạng thái (RL-BASE):** Chưa có mô hình nào được huấn luyện hoặc lưu trữ tại đây.

## 1. Quy ước cấu trúc lưu trữ (dự kiến cho giai đoạn thực nghiệm)

```text
ml/models/
└── <task>/                  # sentiment | topic
    └── <model_name>/        # naive_bayes | xgboost | xlm_roberta | mbert | topic_classifier
        └── <model_version>/ # v1.0.0 hoặc run_id
            ├── metadata.json
            ├── metrics.json
            └── <weights/vectorizer files>
```

## 2. Bắt buộc trong `metadata.json`

Tuân thủ `ModelArtifactMetadata` (`ml/src/common/contracts.py`):
- `model_name`, `model_version`, `task`, `framework`
- `dataset_version`, `split_id`, `random_seed`
- `label_mapping`
- `artifact_files`, `created_at_utc`

## 3. Quy tắc quản lý trên Git

- Không bao giờ commit trọng số mô hình (`.pt`, `.pth`, `.safetensors`, `.bin`, `.joblib`, `.pkl`, `.ubj`) vào Git.
- Chỉ theo dõi qua MLflow Artifact Store hoặc DVC metadata (`.dvc`).
