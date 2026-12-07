# GeoTech Account Takeover Investigation (Data Analyst Intern Take-Home)

## Project Structure
```
geotech-fraud-case/
├── data/
│   ├── customers.csv           # Bảng hồ sơ 3 khách hàng gốc (Thao, Minh, Lan)
│   ├── transactions.csv      # Bảng 21 giao dịch tháng 09/2020 (GMT+7)
│   └── data_dictionary.docx  # Tài liệu đặc tả schema, validation rules & giả định
├── src/
│   ├── part1_analysis.ipynb     # Script Python kiểm tra lỗi dữ liệu, tính khoảng cách & vận tốc
│   ├── part1_queries.sql     # Câu truy vấn SQLite tìm thiết bị dùng chung giữa các khách hàng
│   └── part2_signals.ipynb      # Hàm Python cài đặt tín hiệu phát hiện gian lận mới
├── tests/
│   └── test_data_quality.py  # Unit tests kiểm định chất lượng dữ liệu
├── report/
│   └── writeup.md            # Báo cáo tổng hợp Parts 1–3 & sơ đồ luồng AI Agent (nộp GitHub)
├── requirements.txt          # Các thư viện phụ thuộc (pandas, pytest)
└── README.md                 # Hướng dẫn cài đặt, chạy code và cấu trúc repo