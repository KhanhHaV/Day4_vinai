# TravelBuddy: Trợ Lý Du Lịch Thông Minh (AI Agent)

## Tổng Quan Dự Án

TravelBuddy là một ứng dụng AI Agent được thiết kế để hỗ trợ người dùng lập kế hoạch du lịch tại Việt Nam một cách hiệu quả. Sử dụng sức mạnh của **LangGraph** và **Google Gemini AI**, agent có khả năng xử lý các yêu cầu phức tạp từ tìm vé máy bay, đặt phòng khách sạn đến cân đối ngân sách cá nhân.

## Các Tính Năng Chính

- **Tìm kiếm chuyến bay**: Tự động tra cứu các đường bay giữa các thành phố lớn.
- **Gợi ý khách sạn**: Lọc danh sách khách sạn theo khu vực, số sao và ngân sách.
- **Quản lý ngân sách**: Tính toán chi tiết các khoản chi và cảnh báo nếu vượt mức cho phép.
- **Tư vấn lịch trình**: Phản hồi thông minh dựa trên sở thích của người dùng.

## Thành Phần Hệ Thống

- `agent.py`: Trái tim của hệ thống, quản lý luồng hội thoại và trạng thái qua StateGraph.
- `tools.py`: Tập hợp các công cụ hỗ trợ truy xuất dữ liệu (vòng lặp bay, khách sạn, ngân sách).
- `system_prompt.txt`: Định nghĩa "nhân cách" và các quy tắc hoạt động của AI.
- `run_test.py`: Bộ script kiểm thử tự động cho các tình huống mẫu.

## Hướng Dẫn Cài Đặt

1. **Chuẩn bị môi trường**:
   Đảm bảo bạn đã cài đặt Python 3.8 trở lên.

2. **Cài đặt thư viện**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Cấu hình API**:
   Tạo file `.env` và thêm khóa API của Google:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key
   ```

## Khởi Chạy

Chạy lệnh sau để bắt đầu trò chuyện với TravelBuddy hoặc thực hiện kiểm thử:
```bash
python run_test.py
```

## Lưu Ý Quan Trọng

- Ứng dụng tập trung hoàn toàn vào mảng du lịch. Các yêu cầu ngoài lề sẽ bị từ chối theo thiết kế.
- Dữ liệu về chuyến bay và khách sạn hiện tại là dữ liệu giả lập (Mock Data) phục vụ mục đích trình diễn kỹ thuật.
- Yêu cầu kết nối mạng ổn định để giao tiếp với mô hình Gemini.