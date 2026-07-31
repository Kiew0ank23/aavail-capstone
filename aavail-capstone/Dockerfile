# 1. Đổi sang phiên bản Python 3.11-slim
FROM python:3.11-slim

# 2. Tạo và chuyển hướng làm việc vào thư mục /app bên trong Docker
WORKDIR /app

# 3. Copy tệp danh sách thư viện cần thiết vào container
COPY requirements.txt .

# 4. Cài đặt tất cả thư viện Python
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy toàn bộ mã nguồn của dự án từ máy bạn vào container
COPY . .

# 6. Mở cổng 8080 cho Flask API
EXPOSE 8080

# 7. Lệnh tự động chạy Flask API khi container khởi động
CMD ["python", "-m", "api.app"]