# Деплой на Heroku

⚠️ **Важно**: Heroku больше не предоставляет бесплатный план. Нужна платная подписка ($5/месяц минимум).

## Установка Heroku CLI

1. Скачай и установи [Heroku CLI](https://devcenter.heroku.com/articles/heroku-cli)
2. Перезапусти терминал

## Деплой

```bash
# Войди в Heroku
heroku login

# Создай приложение
heroku create aishabot

# Добавь buildpack для Python
heroku buildpacks:set heroku/python

# Загрузи код
git push heroku main

# Запусти worker (не web dyno!)
heroku ps:scale web=0 worker=1

# Проверь логи
heroku logs --tail
```

## Если нужно обновить бота

```bash
git add .
git commit -m "Update bot"
git push heroku main
heroku restart
```

## Проверка статуса

```bash
heroku ps
heroku logs --tail
```

---

## Рекомендация

Используй **Render.com** или **Railway.app** - они предоставляют бесплатный план для ботов!
