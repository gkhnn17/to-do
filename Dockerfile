# Python 3.12 imajını kullanıyoruz
FROM python:3.12-slim

# Çalışma dizinini ayarlıyoruz
WORKDIR /app

# Gereksinim dosyasını kopyalayıp kuruyoruz
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Proje dosyalarını kopyalıyoruz
COPY . .

# FastAPI'nin çalışacağı portu açıyoruz
EXPOSE 8000

# Uygulamayı başlatma komutu
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
