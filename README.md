# ReviewLens AI

**Customer Review Sentiment & Topic Analysis Platform**

---

## 1. Giới thiệu dự án

**ReviewLens AI** là hệ thống Web Application tích hợp Trí tuệ Nhân tạo / Học máy (AI/ML) nhằm hỗ trợ phân tích cảm xúc (Sentiment Analysis) và tự động phân loại chủ đề (Topic Classification) từ đánh giá sản phẩm của khách hàng.

Dự án được tổ chức theo kiến trúc **Monorepo**, tách bạch rõ các thành phần ứng dụng web (`frontend`, `backend`), dịch vụ suy luận AI (`ai-service`), nghiên cứu và huấn luyện mô hình (`ml`), vận hành MLOps (`mlops`), kiểm thử (`tests`) và tài liệu kỹ thuật (`docs`).

---

## 2. Mục tiêu dự án

- Xây dựng nền tảng phân tích cảm xúc và phân loại chủ đề đánh giá sản phẩm có khả năng so sánh hiệu năng giữa nhiều mô hình Machine Learning / Deep Learning.
- **Đáp ứng CLO1**: Thực hiện quy trình thực nghiệm mô hình Machine Learning bài bản (tiền xử lý dữ liệu, huấn luyện, đánh giá, so sánh và theo dõi kết quả).
- **Đáp ứng CLO2**: Áp dụng thực hành MLOps, quản lý dữ liệu và mô hình (DVC, MLflow), đóng gói container (Docker, Docker Compose), và tích hợp/triển khai tự động (CI/CD với GitHub Actions).

---

## 3. Thông tin học phần

| Thông tin | Chi tiết |
| :--- | :--- |
| **Tên dự án** | ReviewLens AI — Customer Review Sentiment & Topic Analysis Platform |
| **Mã học phần** | `INT14151` |
| **Nhóm thực hiện** | Nhóm 09 |
| **Giảng viên hướng dẫn** | Hà Thị Thanh |
| **Kiến trúc mã nguồn** | Monorepo |
| **Repository** | `https://github.com/ToAnhTuan1806/reviewlens-ai.git` |
| **Giai đoạn hiện tại** | `RL-F01` — Repository Foundation |

---

## 4. Danh sách thành viên

Tất cả 04 thành viên đều đảm nhiệm vai trò **Full-stack Developer**:

| STT | Họ và tên | Mã sinh viên | Vai trò |
| :-: | :--- | :--- | :--- |
| 1 | Tô Anh Tuấn | `B24DTCN390` | Full-stack Developer |
| 2 | Cao Chí Thiện | `B24DTCN401` | Full-stack Developer |
| 3 | Đỗ Đức Mạnh | `B24DTCN365` | Full-stack Developer |
| 4 | Trần Thị Thu Trang | `B24DTCN451` | Full-stack Developer |

---

## 5. Bảng phân công đã chốt

| Thành viên | Mã sinh viên | Chức năng ứng dụng | Mô hình AI/ML | Hạ tầng / MLOps / Kiến trúc |
| :--- | :--- | :--- | :--- | :--- |
| **Tô Anh Tuấn** | `B24DTCN390` | Authentication, Users, Products | Naive Bayes | GitHub Actions, CI/CD, Shared Architecture, API Contract, ML Pipeline |
| **Cao Chí Thiện** | `B24DTCN401` | Reviews, CSV Import, Sentiment Analysis | XLM-RoBERTa | DVC, Dataset Management |
| **Đỗ Đức Mạnh** | `B24DTCN365` | Topic Classification, Search, History | XGBoost + CountVectorizer, Topic Classifier | Docker, Docker Compose |
| **Trần Thị Thu Trang** | `B24DTCN451` | Dashboard, Statistics, Model Comparison | BERT-based Sentiment Classifier | MLflow, Design System, Benchmark |

---

## 6. Định hướng công nghệ

> **Lưu ý:** Các công nghệ ngoài phạm vi phân công đã chốt bên trên hiện mới ở mức **đề xuất**, chưa được phê duyệt chính thức và chưa được khởi tạo trong giai đoạn `RL-F01`.

- **Đã chốt theo phân công nhóm**:
  - Mô hình ML/NLP: Naive Bayes, XLM-RoBERTa, XGBoost + CountVectorizer, BERT-based Sentiment Classifier, Topic Classifier.
  - MLOps & DevOps: GitHub Actions (CI/CD), DVC (Dataset Management), MLflow (Experiment Tracking), Docker & Docker Compose.
- **Đề xuất (chưa phê duyệt chính thức)**:
  - Frontend: SPA hiện đại (đề xuất React / TypeScript — sẽ chốt ở giai đoạn thiết kế kiến trúc).
  - Backend API: Python web framework (đề xuất FastAPI kèm Alembic migration — sẽ chốt ở giai đoạn thiết kế kiến trúc).
  - AI Inference Service: Dịch vụ Python độc lập phục vụ suy luận mô hình (đề xuất FastAPI/Uvicorn — sẽ chốt ở giai đoạn thiết kế kiến trúc).
  - Cơ sở dữ liệu: Hệ quản trị cơ sở dữ liệu quan hệ (đề xuất PostgreSQL — sẽ chốt ở giai đoạn thiết kế cơ sở dữ liệu).

---

## 7. Cấu trúc repository

```text
reviewlens-ai/
├── frontend/                  # Ứng dụng giao diện người dùng (chưa khởi tạo)
│   ├── src/                   # Mã nguồn giao diện
│   └── public/                # Tài nguyên tĩnh công khai
├── backend/                   # Dịch vụ Backend API & nghiệp vụ (chưa khởi tạo)
│   ├── app/                   # Mã nguồn ứng dụng Backend
│   ├── tests/                 # Kiểm thử Backend
│   └── alembic/               # Migration cơ sở dữ liệu (đề xuất)
├── ai-service/                # Dịch vụ suy luận AI/ML (chưa khởi tạo)
│   ├── app/                   # Mã nguồn dịch vụ suy luận
│   └── tests/                 # Kiểm thử dịch vụ suy luận
├── ml/                        # Nghiên cứu, dữ liệu và huấn luyện mô hình ML
│   ├── data/                  # Dữ liệu huấn luyện/kiểm thử (quản lý qua DVC, bỏ qua file nặng trên Git)
│   ├── notebooks/             # Notebook phân tích & thử nghiệm
│   ├── configs/               # File cấu hình thực nghiệm
│   ├── models/                # Artifact mô hình (bỏ qua file nhị phân nặng trên Git)
│   ├── tests/                 # Kiểm thử pipeline ML
│   └── src/                   # Mã nguồn pipeline ML
│       ├── preprocessing/     # Tiền xử lý dữ liệu
│       ├── training/          # Huấn luyện mô hình
│       └── evaluation/        # Đánh giá và so sánh mô hình
├── mlops/                     # Cấu hình vận hành MLOps (DVC, MLflow, Docker...)
├── tests/                     # Kiểm thử tích hợp / E2E toàn hệ thống
├── docs/                      # Tài liệu dự án
│   ├── requirements/          # Đặc tả yêu cầu
│   ├── architecture/          # Thiết kế kiến trúc
│   ├── database/              # Thiết kế cơ sở dữ liệu
│   ├── api/                   # Đặc tả API Contract
│   ├── qa/                    # Kế hoạch và báo cáo kiểm thử
│   └── planning/              # Kế hoạch triển khai theo giai đoạn
├── .github/
│   └── workflows/             # Quy trình CI/CD với GitHub Actions
├── .gitignore                 # Quy tắc loại trừ file không theo dõi bằng Git
├── .gitattributes             # Chuẩn hóa line endings (LF) và khai báo file binary
├── .env.example               # Mẫu biến môi trường (chỉ chứa placeholder)
└── README.md                  # Tài liệu tổng quan repository
```

---

## 8. Quy trình Git

### 8.1. Chiến lược nhánh (dự kiến)

- `main`: Nhánh ổn định, phản ánh phiên bản đã được kiểm duyệt.
- `dev`: Nhánh tích hợp chung của nhóm trước khi đưa lên `main`.
- `feature/tuan`: Nhánh phát triển của Tô Anh Tuấn.
- `feature/thien`: Nhánh phát triển của Cao Chí Thiện.
- `feature/manh`: Nhánh phát triển của Đỗ Đức Mạnh.
- `feature/trang`: Nhánh phát triển của Trần Thị Thu Trang.

**Luồng hợp nhất dự kiến:**

```text
feature/*  --->  dev  --->  main
```

### 8.2. Cấu trúc Git Worktree (dự kiến)

| Đường dẫn Worktree | Nhánh tương ứng |
| :--- | :--- |
| `F:\PTIT_AI_PROJECT\reviewlens-ai` | `main` |
| `F:\PTIT_AI_PROJECT\integration` | `dev` |
| `F:\PTIT_AI_PROJECT\tuan` | `feature/tuan` |
| `F:\PTIT_AI_PROJECT\thien` | `feature/thien` |
| `F:\PTIT_AI_PROJECT\manh` | `feature/manh` |
| `F:\PTIT_AI_PROJECT\trang` | `feature/trang` |

> **Ghi chú:** Chiến lược nhánh và cấu trúc Worktree trên chỉ mới được ghi nhận trong tài liệu ở giai đoạn `RL-F01`; việc tạo nhánh và thiết lập Worktree do Owner trực tiếp thực hiện.

---

## 9. Trạng thái dự án

- **Giai đoạn hiện tại:** `RL-F01` — Repository Foundation (Hoàn thiện khung thư mục và các tệp cấu hình nền tảng).
- **Phạm vi đã thực hiện:**
  - Thiết lập cấu trúc thư mục Monorepo kèm `.gitkeep` cho các thư mục rỗng.
  - Thiết lập `.gitignore`, `.gitattributes`, `.env.example`, và `README.md`.
- **Chưa triển khai:**
  - Chưa khởi tạo dự án Frontend, Backend, AI Service hay cơ sở dữ liệu.
  - Chưa cài đặt dependencies, chưa xây dựng nghiệp vụ, chưa tạo dataset và chưa huấn luyện mô hình ML.
  - Các hạng mục trên sẽ được thực hiện ở các giai đoạn tiếp theo sau khi kiến trúc và đặc tả được phê duyệt.
