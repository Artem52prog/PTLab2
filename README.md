# Лабораторная работа № 2 по дисциплине «Технологии программирования»

Учебный проект интернет-магазина, реализованный на Django по модели MVC.
За основу взят проект <https://github.com/kpdvstu/PTLab2>.

## Структура проекта

```
PTLab2
├── shop/                 # приложение магазина
│   ├── fixtures/products.yaml
│   ├── migrations/
│   ├── templates/shop/
│   ├── tests/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── tplab2/               # конфигурация проекта
├── manage.py
├── requirements.txt
└── setup.cfg
```

## Запуск

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py loaddata products.yaml
python manage.py runserver
```

Приложение доступно по адресу <http://localhost:8000>.

## Тестирование

```powershell
python manage.py test shop/tests/
```
