from app.main import app

# ده مهم عشان Render / Gunicorn يلقط التطبيق
if __name__ == "__main__":
    app.run()