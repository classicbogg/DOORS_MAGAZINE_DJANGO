### 1) Клонируем репозиторий
```bash
git clone https://github.com/classicbogg/DOORS_MAGAZINE_DJANGO.git
cd DOORS_MAGAZINE_DJANGO
python -m venv .venv
source .venv/Scripts/activate
python --version
pip --version
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
python manage.py createsuperuser

Сохранить зависимости:
pip freeze > requirements.txt


git add .
git commit -m "Update"
git push
