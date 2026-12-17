# Testes e qualidade

Os comandos rodam as ferramentas dentro dos containers e procuram arquivos
somente nas pastas de script/teste do usuário. Não precisam de diretórios ou
testes fornecidos pelo repositório e retornam sucesso com aviso quando não há
arquivos compatíveis.

| Comando | Ação |
| --- | --- |
| `make bash-test` | Executa arquivos `*.bats` em `bash/tests/`. |
| `make powershell-test` | Executa arquivos `*.Tests.ps1` em `powershell/tests/`. |
| `make bash-lint` | ShellCheck e shfmt em `.sh` e `.bats` de scripts/testes Bash. |
| `make powershell-lint` | PSScriptAnalyzer nos `.ps1` de scripts/testes PowerShell. |
| `make bash-format` | Formata `.sh` e `.bats` nas pastas Bash montadas. |
| `make powershell-format` | Formata `.ps1` em scripts/testes PowerShell. |
| `make lint` | Executa os dois linters. |

Formatadores modificam os arquivos nos bind mounts do host. Os alvos de lint e
teste não os alteram. Revise o diff depois de formatar.

ShellCheck, shfmt e Bats são instalados via pacotes Debian no build Bash. Pester
5.7.1 e PSScriptAnalyzer 1.24.0 são instalados da PowerShell Gallery durante o
build PowerShell. Se a Gallery estiver inacessível, o build PowerShell e os
targets correspondentes não poderão concluir. Nenhum teste educacional é
fornecido: os testes versionados apenas verificam a disponibilidade do toolchain.

## GitHub Actions

`bash-ci.yml`, `powershell-ci.yml` e `repository-validation.yml` verificam as
respectivas ferramentas, Compose, documentação, formulários e templates em
Pull Requests e pushes. Os jobs de linguagem usam os mesmos alvos Make e imagens
do ambiente local.

`make validate-repository` requer Python 3.9+ no host; `make repository-test`
executa testes unitários do validador. Consulte [installation.md](installation.md)
para requisitos do host.
