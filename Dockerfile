FROM node:20-alpine AS frontend
WORKDIR /src
COPY frontend/ ./
RUN npm install && npm run build

FROM python:3.11-slim
WORKDIR /app
# Lightweight demo: no trained model is committed to this repository.
RUN pip install --no-cache-dir fastapi 'uvicorn[standard]' numpy pillow python-multipart sqlalchemy 'passlib[bcrypt]' 'bcrypt==4.0.1' pyjwt
COPY backend/ /app/
COPY --from=frontend /src/dist /app/web
COPY deploy.py /app/deploy.py
EXPOSE 10000
CMD ["sh", "-c", "uvicorn deploy:app --host 0.0.0.0 --port ${PORT:-10000}"]
