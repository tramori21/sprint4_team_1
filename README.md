## Sprint 4 — Participant 1

### Запуск (Windows PowerShell)

Copy-Item .env.example .env
docker compose up -d --build

### Проверка

http://localhost:8000/health  
http://localhost:8000/openapi.json
