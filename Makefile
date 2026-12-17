.PHONY: bash powershell bash-shell powershell-shell bash-up powershell-up up down restart ps logs \
	bash-run powershell-run bash-test powershell-test bash-lint powershell-lint \
	bash-format powershell-format lint clean validate-repository repository-test

SANDBOX_UID ?= $(shell id -u 2>/dev/null || echo 1000)
SANDBOX_GID ?= $(shell id -g 2>/dev/null || echo 1000)
export SCRIPT SANDBOX_UID SANDBOX_GID

BASH_RUN = docker compose run --rm --no-deps --entrypoint bash bash
POWERSHELL_RUN = docker compose run --rm --no-deps --entrypoint pwsh powershell

bash: bash-up
	docker compose exec bash bash --noprofile --norc -i

powershell: powershell-up
	docker compose exec powershell pwsh -NoLogo -NoProfile

bash-shell: bash

powershell-shell: powershell

bash-up:
	docker compose up --build --detach bash

powershell-up:
	docker compose up --build --detach powershell

up:
	docker compose up --build --detach

down:
	docker compose down

restart:
	docker compose up --build --detach --force-recreate

ps:
	docker compose ps

logs:
	docker compose logs --tail=100 --follow

bash-run:
	python3 scripts/run_container_script.py bash

powershell-run:
	python3 scripts/run_container_script.py powershell

bash-test:
	$(BASH_RUN) -euc 'if find ../tests -type f -name "*.bats" -print -quit | grep -q .; then bats --recursive ../tests; else echo "No Bats tests found; skipping."; fi'

powershell-test:
	$(POWERSHELL_RUN) -NoLogo -NoProfile -File /opt/sandbox/Invoke-PesterTests.ps1

bash-lint:
	$(BASH_RUN) -euc 'find . ../tests -type f \( -name "*.sh" -o -name "*.bats" \) -print0 | xargs -0 -r shellcheck; find . ../tests -type f \( -name "*.sh" -o -name "*.bats" \) -print0 | xargs -0 -r shfmt -d -i 2'

powershell-lint:
	$(POWERSHELL_RUN) -NoLogo -NoProfile -Command '$$files = @(Get-ChildItem -Path . ../tests -Filter "*.ps1" -File -Recurse -ErrorAction SilentlyContinue); if ($$files.Count -gt 0) { Invoke-ScriptAnalyzer -Path $$files.FullName -EnableExit } else { Write-Host "No PowerShell scripts found; skipping." }'

bash-format:
	$(BASH_RUN) -euc 'find . ../tests -type f \( -name "*.sh" -o -name "*.bats" \) -print0 | xargs -0 -r shfmt -w -i 2'

powershell-format:
	$(POWERSHELL_RUN) -NoLogo -NoProfile -File /opt/sandbox/Format-PowerShell.ps1

lint: bash-lint powershell-lint

validate-repository:
	docker compose config -q
	python3 scripts/validate_repository.py

repository-test:
	python3 -m unittest discover -s tests/repository -v

clean:
	docker compose down
