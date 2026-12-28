# Foundation API Contract (`RL-BASE`)

Tài liệu này mô tả chính xác các endpoint nền tảng **đã triển khai và kiểm chứng** trong `RL-BASE`.

---

## 1. Backend API (`backend/`)

### 1.1. `GET /health`
- **Mục đích:** Kiểm tra tiến trình Backend còn sống (liveness).
- **HTTP `200 OK`:**
```json
{
  "status": "ok",
  "service": "backend",
  "version": "0.1.0"
}
```

### 1.2. `GET /ready`
- **Mục đích:** Kiểm tra kết nối PostgreSQL thực tế bằng câu lệnh `SELECT 1`.
- **HTTP `200 OK` (khi Database sẵn sàng):**
```json
{
  "status": "ready",
  "database": "ready",
  "detail": "SELECT 1 succeeded"
}
```
- **HTTP `503 Service Unavailable` (khi Database không kết nối được):**
```json
{
  "error": {
    "code": "DATABASE_UNAVAILABLE",
    "message": "Database unavailable (OperationalError)",
    "details": null
  }
}
```

### 1.3. `GET /api/v1/system/status`
- **Mục đích:** Tổng hợp trạng thái thực tế của Backend, PostgreSQL (`SELECT 1`) và AI Service (`GET /api/v1/models/status`).
- **HTTP `200 OK`:**
```json
{
  "project": "ReviewLens AI",
  "phase": "RL-BASE",
  "status": "ok",
  "timestamp": "2026-12-28T00:00:00+00:00",
  "components": {
    "backend": { "status": "up", "version": "0.1.0" },
    "database": { "status": "ready", "detail": "SELECT 1 succeeded" },
    "ai_service": {
      "status": "available",
      "service_state": "SERVICE_UP",
      "model_status": "MODEL_NOT_LOADED",
      "device": "cpu",
      "detail": "AI service is running without trained model artifacts; inference is unavailable."
    }
  }
}
```
*(Nếu Database hoặc AI Service không kết nối được, `status` chuyển thành `"degraded"` và thành phần lỗi báo `"unavailable"`.)*

---

## 2. AI Service (`ai-service/`)

### 2.1. `GET /health`
- **HTTP `200 OK`:**
```json
{
  "status": "ok",
  "service": "ai-service",
  "service_state": "SERVICE_UP",
  "version": "0.1.0"
}
```

### 2.2. `GET /ready`
- Khi chưa có mô hình huấn luyện: trả **HTTP `503 Service Unavailable`** với `service_state: "SERVICE_UP"`, `models_ready: false`, `model_status: "MODEL_NOT_LOADED"` và `error.code: "MODEL_NOT_READY"`.

### 2.3. `GET /api/v1/models/status`
- **HTTP `200 OK`:** Trả rõ `service_state`, `model_status` (`MODEL_NOT_LOADED` | `MODEL_READY`), `models_ready`, `device`, `requested_device`, và trạng thái 2 slot `sentiment` / `topic`.

### 2.4. `POST /api/v1/predict`
- Khi chưa có mô hình: luôn trả **HTTP `503 Service Unavailable`** với `error.code: "MODEL_NOT_READY"` — tuyệt đối không sinh dự đoán giả.
