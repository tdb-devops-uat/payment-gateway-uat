.PHONY: preflight up down
preflight:
	@sh scripts/preflight.sh
up:
	docker compose up -d
down:
	docker compose down
