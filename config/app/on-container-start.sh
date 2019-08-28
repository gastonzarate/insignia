# Create migrations based on django models
python manage.py makemigrations

# Migrate created migrations to database
python manage.py migrate

python manage.py collectstatic --clear --noinput

python manage.py loaddata dumpdata

# Start gunicorn server at port 8000 and keep an eye for app code changes
# If changes occur, kill worker and start a new one
gunicorn --reload configurations.wsgi:application -b 0.0.0.0:8000
