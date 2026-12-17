.PHONY: bash-up bash-shell bash-down powershell-up powershell-shell powershell-down down

bash-up:
	docker compose up --build --detach bash

bash-shell:
	docker compose exec bash bash --noprofile --norc -i

bash-down:
	docker compose stop bash

powershell-up:
	docker compose up --build --detach powershell

powershell-shell:
	docker compose exec powershell pwsh -NoLogo -NoProfile

powershell-down:
	docker compose stop powershell

down:
	docker compose down
