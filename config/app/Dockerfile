FROM python:3.5

# Your contacts, so people blame you afterwards
MAINTAINER Gaston Zarate <gaston.z195@gmail.com>

# Sets dumping log messages directly to stream instead of buffering
ENV PYTHONUNBUFFERED 1

# Install python and pip
RUN mkdir /config
ADD app/requirements/base.txt /config/base.txt
ADD app/requirements/production.txt /config/requirements.txt
ADD config/app /config/

# Install dependencies
RUN pip install -r /config/requirements.txt

# Add our code
RUN mkdir /app
ADD app/ /app/
WORKDIR /app

#Archivos estaticos se suben al servidor
ENV DJANGO_SETTINGS_MODULE=configurations.settings.production
ENV DJANGO_SECRET_KEY='ynozdacxox8=yt*o9+m#6*371a1+x_t2)lsff%j-59vlv#ityz'
RUN python manage.py collectstatic --clear --noinput

# Open port 8000 to outside world
EXPOSE 8000

# Run the image as a non-root user
RUN adduser --disabled-password myuser
USER myuser

# When container starts, this script will be executed.
# Note that it is NOT executed during building
CMD ["sh", "/config/on-container-start.sh"]

