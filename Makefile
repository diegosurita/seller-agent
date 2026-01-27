.PHONY: up down restart

up:
	docker-compose up -d

down:
	docker-compose down -v

restart: down up