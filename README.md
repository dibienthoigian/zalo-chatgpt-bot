# Zalo ChatGPT Bot

## Cài đặt
```bash
pip install -r requirements.txt
```

## Cấu hình
Tạo file `.env` và điền:
- `OPENAI_API_KEY` – API key từ https://platform.openai.com
- `ZALO_OA_ACCESS_TOKEN` – Token từ https://oa.zalo.me

## Chạy bot
```bash
python main.py
```

## Triển khai
- Có thể dùng với dịch vụ như [Render.com], [Railway], hoặc test bằng [ngrok](https://ngrok.com).
- Trỏ webhook OA Zalo về `/zalo-webhook` (HTTPS).
