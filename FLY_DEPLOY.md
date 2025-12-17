# Деплой на Fly.io

## Шаг 1: Установка Fly CLI

### Windows:
```powershell
powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
```

### Mac/Linux:
```bash
curl -L https://fly.io/install.sh | sh
```

После установки перезапусти терминал.

## Шаг 2: Регистрация и вход

```bash
# Зарегистрируйся и войди
fly auth signup
# или если уже есть аккаунт
fly auth login
```

## Шаг 3: Деплой бота

```bash
# Запусти приложение
fly launch --no-deploy

# Когда спросит:
# - Choose an app name: aishabot (или оставь автоматическое)
# - Choose a region: выбери ближайший регион (например, Amsterdam)
# - Would you like to set up a PostgreSQL database? NO
# - Would you like to set up an Upstash Redis database? NO

# Теперь задеплой
fly deploy

# Проверь статус
fly status

# Посмотри логи
fly logs
```

## Управление ботом

```bash
# Посмотреть логи в реальном времени
fly logs -a aishabot

# Перезапустить
fly apps restart aishabot

# Остановить
fly scale count 0

# Запустить снова
fly scale count 1

# Проверить статус
fly status
```

## Обновление бота

Когда нужно обновить код:

```bash
git add .
git commit -m "Update bot"
git push origin main
fly deploy
```

## Бесплатный план

Fly.io предоставляет бесплатно:
- 3 маленьких VM (256MB RAM)
- 160GB трафика в месяц
- Этого достаточно для Telegram бота 24/7!

## Важно

- Бот будет работать 24/7 бесплатно
- Логи можно смотреть через `fly logs`
- Если нужно изменить регион: `fly regions set ams` (Amsterdam)
