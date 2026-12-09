FROM python:3.10-slim

# অডিও প্রসেসিংয়ের জন্য FFmpeg ইনস্টল করা হচ্ছে
RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
CMD ["python", "bot.py"]
