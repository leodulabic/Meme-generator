# Koristimo službenu Python 3.12 slim sliku
FROM python:3.12-slim

# Postavljamo radni direktorij unutar kontejnera
WORKDIR /app

# Instaliramo sistemske fontove
RUN apt-get update && apt-get install -y --no-install-recommends \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

# Kopiramo projektne datoteke u kontejner
COPY . .

# Instaliramo Python biblioteke
RUN pip install --no-cache-dir -r requirements.txt

# Definiramo port aplikacije
ENV PORT=5000

# Otvaramo port 5000
EXPOSE 5000

# Pokrećemo Flask aplikaciju
CMD ["python", "app.py"]
