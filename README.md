# Online Shop

Учебный проект-репозиторий для практической работы №3: **«Понятие репозитория проекта. Структура проекта»**.

## Описание
Мини-приложение онлайн-магазина на Flask: список товаров, корзина в сессии, простые эндпоинты и автотесты.

## Стек
- Python 3.10+
- Flask 3.x
- Pytest

## Структура
```
ProjectRepo_OnlineShop/
├─ src/
│  └─ onlineshop/
│     ├─ __init__.py
│     ├─ app.py
│     └─ products.py
├─ tests/
│  └─ test_app.py
├─ docs/
│  ├─ architecture.md
│  └─ setup_guide.md
├─ .gitignore
├─ requirements.txt
└─ README.md
```

## Быстрый старт
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app src/onlineshop/app.py run
```
Откройте http://127.0.0.1:5000

## Команды Git (пример)
```bash
git init
git remote add origin https://github.com/<ваш_логин>/ProjectRepo.git
git add .
git commit -m "Init: базовая структура проекта"
git branch -M main
git push -u origin main

git switch -c develop
# внести изменения
git add .
git commit -m "Feature: обновление логики корзины"
git switch main
git merge --no-ff develop -m "Merge develop into main"
git push
```