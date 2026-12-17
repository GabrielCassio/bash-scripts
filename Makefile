.PHONY: bash-up bash-shell bash-down bash-lint bash-format bash-format-check bash-test bash-ci \
	powershell-up powershell-shell powershell-down powershell-lint powershell-format powershell-test powershell-ci \
	validate-repository repository-test down

BASH_RUN = docker compose run --rm --no-deps --entrypoint bash bash
POWERSHELL_RUN = docker compose run --rm --no-deps --entrypoint pwsh powershell
BASH_FORMAT_RUN = docker compose run --rm --no-deps --user $$(id -u):$$(id -g) --volume "$(CURDIR):/workspace" --entrypoint bash bash
POWERSHELL_FORMAT_RUN = docker compose run --rm --no-deps --user $$(id -u):$$(id -g) --volume "$(CURDIR):/workspace" --entrypoint pwsh powershell

bash-up:
	docker compose up --build --detach bash

bash-shell:
	docker compose exec bash bash --noprofile --norc -i

bash-down:
	docker compose stop bash

bash-lint:
	$(BASH_RUN) -euc 'find . -type f \( -name "*.sh" -o -name "*.bats" \) -not -path "./.git/*" -print0 | xargs -0 -r shellcheck; find . -type f \( -name "*.sh" -o -name "*.bats" \) -not -path "./.git/*" -print0 | xargs -0 -r shfmt -d -i 2'

bash-format:
	$(BASH_FORMAT_RUN) -euc 'find . -type f \( -name "*.sh" -o -name "*.bats" \) -not -path "./.git/*" -print0 | xargs -0 -r shfmt -w -i 2'

bash-format-check:
	$(BASH_RUN) -euc 'find . -type f \( -name "*.sh" -o -name "*.bats" \) -not -path "./.git/*" -print0 | xargs -0 -r shfmt -d -i 2'

bash-test:
	$(BASH_RUN) -euc 'bats tests/bash'

bash-ci: bash-lint bash-test

powershell-up:
	docker compose up --build --detach powershell

powershell-shell:
	docker compose exec powershell pwsh -NoLogo -NoProfile

powershell-down:
	docker compose stop powershell

powershell-lint:
	$(POWERSHELL_RUN) -NoLogo -NoProfile -Command 'Invoke-ScriptAnalyzer -Path . -Recurse -EnableExit'

powershell-format:
	$(POWERSHELL_FORMAT_RUN) -NoLogo -NoProfile -File ./environments/scripts/Format-PowerShell.ps1

powershell-test:
	$(POWERSHELL_RUN) -NoLogo -NoProfile -Command 'Invoke-Pester -Path ./tests/powershell -CI'

powershell-ci: powershell-lint powershell-test

validate-repository:
	docker compose config -q
	python3 scripts/validate_repository.py

repository-test:
	python3 -m unittest discover -s tests/repository -v

down:
	docker compose down
