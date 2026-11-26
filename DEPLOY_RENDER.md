# Render deployment

## Render
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn wsgi:app`
- Persistent disk mount: `/data`
- Database: `/data/ecommerce.db`

## Environment variables
Set these in Render:
- `SECRET_KEY` (Render can generate this)
- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET`
- `DB_PATH=/data/ecommerce.db`

The first production start copies the bundled `ecommerce.db` to the persistent disk if the disk database does not exist, then runs initialization/migrations.

## Security
Change the default admin password immediately after first login. Never commit `.env` or Cloudinary secrets.
