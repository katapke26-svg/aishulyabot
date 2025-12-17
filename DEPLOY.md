# Инструкция по деплою бота на Render.com

## Шаг 1: Подготовка

1. Зарегистрируйся на [Render.com](https://render.com) (можно через GitHub)
2. Создай репозиторий на GitHub и загрузи туда все файлы проекта

## Шаг 2: Загрузка на GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/твой-username/твой-репозиторий.git
git push -u origin main
```

## Шаг 3: Деплой на Render

1. Зайди на [Render Dashboard](https://dashboard.render.com/)
2. Нажми "New +" → "Background Worker"
3. Подключи свой GitHub репозиторий
4. Настройки:
   - **Name**: telegram-bot (или любое имя)
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
5. Нажми "Create Background Worker"

## Готово!

Бот будет работать 24/7 бесплатно на Render.

---

## Альтернатива: Railway.app

1. Зарегистрируйся на [Railway.app](https://railway.app)
2. Нажми "New Project" → "Deploy from GitHub repo"
3. Выбери свой репозиторий
4. Railway автоматически определит Python проект и запустит бота

---

## Альтернатива: PythonAnywhere

1. Зарегистрируйся на [PythonAnywhere.com](https://www.pythonanywhere.com)
2. Перейди в "Consoles" → "Bash"
3. Загрузи файлы:
```bash
git clone https://github.com/твой-username/твой-репозиторий.git
cd твой-репозиторий
pip install -r requirements.txt
```
4. Создай задачу в разделе "Tasks" для запуска `python bot.py`

---

## Важно!

- Убедись что токен бота в `bot.py` правильный
- Все файлы из папки `data/` должны быть в репозитории
- После деплоя бот начнёт работать автоматически
