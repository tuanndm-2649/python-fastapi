# TaskHub API

Backend quản lý project và task, sử dụng FastAPI, SQLAlchemy và PostgreSQL.

## Yêu cầu

- Python 3.15 trở lên
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL đang chạy

## Cài đặt

```bash
uv sync
cp .env.example .env
```

Tạo tài khoản và database PostgreSQL, sau đó cập nhật `.env`:

```dotenv
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@localhost:5432/DATABASE_NAME
```

Không commit file `.env` chứa thông tin thật.

## Chạy migration

```bash
uv run alembic upgrade head
```

## Chạy Redis và Mailpit

Redis dùng để cache danh sách tag.
Mailpit dùng để nhận email thông báo comment khi chạy local.

```bash
docker run -d --name taskhub-redis -p 6379:6379 redis:7
docker run -d --name taskhub-mailpit -p 1025:1025 -p 8025:8025 axllent/mailpit
```

Cấu hình trong `.env`:

```dotenv
REDIS_URL=redis://localhost:6379/0
SMTP_HOST=localhost
SMTP_PORT=1025
SMTP_FROM=no-reply@taskhub.local
```

- Xem email đã gửi: <http://localhost:8025>
- Không đặt `REDIS_URL` thì API vẫn chạy bình thường, chỉ là không dùng cache.

## Chạy ứng dụng

```bash
uv run uvicorn demo_fastapi.main:app --reload
```

- Health check: <http://127.0.0.1:8000/health>
- Swagger UI: <http://127.0.0.1:8000/docs>

## Chạy bằng Docker

Đặt `SECRET_KEY` trong `.env`, rồi chạy:

```bash
docker compose up -d --build
```

- Gồm 4 service: `app`, `db` (PostgreSQL), `redis`, `mailpit`.
- Migration tự chạy khi `app` khởi động.
- API: <http://localhost:8000/docs>, xem email: <http://localhost:8025>.
- Xem log: `docker compose logs -f app`.
- Dừng: `docker compose down` (thêm `-v` để xoá luôn dữ liệu DB).

## Cấu hình khác

- `CORS_ORIGINS`: danh sách origin của frontend, ngăn cách bằng dấu phẩy.
  Mặc định `http://localhost:3000`.
- `LOG_LEVEL`: mức log (`DEBUG`, `INFO`, `WARNING`, ...). Mặc định `INFO`.

## Khi thay đổi model

```bash
uv run alembic revision --autogenerate -m "describe schema change"
```

Kiểm tra file migration vừa sinh trong `alembic/versions/`, rồi áp dụng:

```bash
uv run alembic upgrade head
```

## Cấu trúc chính

```text
src/demo_fastapi/
├── main.py       # Khởi tạo ứng dụng
├── database.py   # Kết nối database và session
├── models/       # SQLAlchemy models
├── schemas/      # Schema dữ liệu API
├── crud/         # Thao tác database
└── routers/      # API endpoints

alembic/          # Cấu hình và lịch sử migration
```
