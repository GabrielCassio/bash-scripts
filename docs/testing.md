# Testes e qualidade

## Comandos

Execute os comandos na raiz do repositório. As ferramentas de cada linguagem
rodam no container correspondente; não é necessário instalá-las no host.

| Comando | Resultado |
| --- | --- |
| `make bash-lint` | Executa ShellCheck e verifica o estilo dos arquivos `.sh` e `.bats` com shfmt. |
| `make bash-format` | Formata arquivos `.sh` e `.bats` com shfmt. |
| `make bash-format-check` | Verifica o formato Bash e Bats sem alterar arquivos. |
| `make bash-test` | Executa os testes Bats em `tests/bash/`. |
| `make bash-ci` | Executa análise estática e testes Bash. |
| `make powershell-lint` | Executa PSScriptAnalyzer nos arquivos `.ps1` do repositório. |
| `make powershell-format` | Formata arquivos `.ps1` usando `Invoke-Formatter`. |
| `make powershell-test` | Executa os testes Pester em `tests/powershell/`. |
| `make powershell-ci` | Executa análise estática e testes PowerShell. |
| `make validate-repository` | Valida Compose e links locais em Markdown. |
| `make repository-test` | Testa o validador de links usando `unittest`. |

Os comandos `make bash-format` e `make powershell-format` modificam arquivos do
projeto e devem ser usados intencionalmente; revise o diff depois de executá-los.
Somente esses comandos montam o repositório com escrita no container, usando o
UID/GID do usuário do host. Os comandos de lint e teste mantêm o mount somente
leitura e não alteram o código do host.

`make validate-repository` e `make repository-test` também usam Python 3.9+ no
host para verificar links locais e testar o validador. Python não é necessário
para os containers ou para os testes de Bash/PowerShell.

## Ferramentas e escopo atual

O ambiente Bash instala ShellCheck, shfmt e Bats a partir dos pacotes Debian.
O ambiente PowerShell instala Pester 5.7.1 e PSScriptAnalyzer 1.24.0 da
PowerShell Gallery; `Invoke-Formatter` vem com PSScriptAnalyzer. Os testes atuais
são verificações de fumaça para confirmar a disponibilidade dos shells e
ferramentas; os testes de scripts didáticos serão adicionados junto com os
próprios exemplos nas fases de conteúdo.

Os workflows `bash-ci.yml`, `powershell-ci.yml` e
`repository-validation.yml` executam os respectivos comandos em Pull Requests e
pushes. Todos usam permissões somente de leitura para o conteúdo do repositório.

## Execução local

Os workflows usam Docker Compose e GNU Make no runner Linux. Para reproduzir as
verificações, instale Docker com Compose v2 e GNU Make no host e execute os
comandos acima. Consulte [environment-setup.md](environment-setup.md) para os
pré-requisitos e limitações de Windows/macOS.
