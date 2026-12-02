# Практическая работа №3 — Docker, Docker Compose и Cloud-развёртывание

## Запуск проектов (Части 1 и 2)

Перейдите в папку нужного проекта и выполните:
```
docker compose up -d --build
docker compose ps
```

Перед запуском следующего проекта (чтобы освободить порты):
```
docker compose down
```

## Развёртывание на Render (Часть 3)

1. Загрузите нужную папку из part3_cloud/ в репозиторий GitHub (или весь каталог, указав Root Directory в настройках Render).
2. На dashboard.render.com выберите **New -> Web Service**, подключите репозиторий и выберите **Runtime: Docker**.
