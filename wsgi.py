"""Production WSGI entrypoint for Gunicorn/Render."""
import os
import shutil
from pathlib import Path

# If a Render persistent disk is configured and is empty on first deploy,
# seed it from the bundled database so existing products/orders are retained.
project_dir = Path(__file__).resolve().parent
bundled_db = project_dir / 'ecommerce.db'
db_path = Path(os.environ.get('DB_PATH', str(bundled_db)))

if db_path != bundled_db and not db_path.exists() and bundled_db.exists():
    db_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(bundled_db, db_path)

from app import app, init_db, migrate_db

with app.app_context():
    init_db()
    migrate_db()
