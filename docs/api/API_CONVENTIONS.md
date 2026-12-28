# Quy ước API — ReviewLens AI

## 1. Quy ước URL & Phiên bản

- Endpoint hạ tầng (không đánh phiên bản): `/health`, `/ready`.
- Toàn bộ endpoint ứng dụng dùng tiền tố `/api/v1/...`.
- Danh từ số nhiều, `kebab-case` hoặc `snake_case` nhất quán (ví dụ: `/api/v1/products`, `/api/v1/reviews`, `/api/v1/system/status`).
- Frontend luôn gọi đường dẫn tương đối `/api/v1/...` (proxy qua Vite ở dev hoặc Nginx trong Docker).

## 2. Quy ước mã trạng thái HTTP

- `200 OK`: Truy vấn / cập nhật thành công.
- `201 Created`: Tạo mới tài nguyên thành công.
- `400 Bad Request` / `422 Unprocessable Entity`: Dữ liệu đầu vào không hợp lệ.
- `401 Unauthorized` / `403 Forbidden`: Thiếu xác thực hoặc không đủ quyền.
- `404 Not Found`: Không tìm thấy tài nguyên.
- `503 Service Unavailable`: Database hoặc AI model chưa sẵn sàng (`DATABASE_UNAVAILABLE`, `MODEL_NOT_READY`).

## 3. Định dạng lỗi thống nhất (Standard Error Envelope)

Cả `backend` và `ai-service` đều trả về cấu trúc JSON lỗi thống nhất:

```json
{
  "error": {
    "code": "MODEL_NOT_READY",
    "message": "No trained model artifacts are loaded. Prediction is unavailable.",
    "details": null
  }
}
```

## 4. Quy tắc bảo mật & trung thực dữ liệu

- Không trả về stack trace, mật khẩu hay `DATABASE_URL` trong thông báo lỗi API.
- Không bao giờ trả về kết quả dự đoán giả hoặc điểm độ tin cậy ngẫu nhiên khi mô hình chưa được tải.
