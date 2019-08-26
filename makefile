.PHONY: all build push deploy run stop

all: build push deploy

build:
	sudo docker build -t gastonzarate/insignia:latest -f config/app/Dockerfile .

push:
	sudo docker push gastonzarate/insignia:latest

deploy:
	eb deploy

run:
	docker-compose up -d

stop:
	docker-compose down
