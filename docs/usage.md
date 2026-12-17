# Uso

Execute os comandos na raiz do repositório. `make bash` e `make powershell`
constroem/iniciam o serviço correspondente e abrem seu shell interativo. O
processo de espera do container não executa scripts do usuário.

## Make

| Comando | Comportamento |
| --- | --- |
| `make bash` | Inicia o serviço Bash e abre Bash interativo. |
| `make powershell` | Inicia PowerShell e abre o terminal interativo. |
| `make up` | Constrói/inicia os dois serviços em segundo plano. |
| `make down` | Para e remove containers/redes; preserva os arquivos montados do host. |
| `make restart` | Reconstrói/recria ambos os serviços; preserva dados. |
| `make ps` | Mostra estado dos serviços. |
| `make logs` | Acompanha logs dos containers. |
| `make bash-run SCRIPT=arquivo.sh` | Executa explicitamente um arquivo em `bash/scripts/`. |
| `make powershell-run SCRIPT=arquivo.ps1` | Executa explicitamente um arquivo em `powershell/scripts/`. |
| `make bash-test` | Executa Bats; informa e ignora quando não há testes. |
| `make powershell-test` | Executa Pester; informa e ignora quando não há testes. |
| `make bash-lint` | Executa ShellCheck e verifica shfmt. |
| `make powershell-lint` | Executa PSScriptAnalyzer nos scripts encontrados. |
| `make bash-format` | Formata `.sh`/`.bats` nas pastas Bash montadas. |
| `make powershell-format` | Formata `.ps1` nas pastas PowerShell montadas. |
| `make lint` | Executa as análises estáticas das duas linguagens. |
| `make clean` | Equivale a `make down`; não apaga dados persistidos no host. |

O `SCRIPT` precisa ser relativo, ficar dentro da pasta de scripts da linguagem e
ter a extensão correspondente. Caminhos absolutos, `..`, symlinks que escapam da
pasta e arquivos inexistentes são recusados. O runner preserva o código de saída
do script; quando ele falha, o GNU Make retorna um código diferente de zero
(normalmente `2`) para indicar que a receita falhou.

## Docker Compose direto

```sh
docker compose up --build --detach bash
docker compose exec bash bash --noprofile --norc -i
docker compose exec bash bash --noprofile --norc -- /workspace/bash/scripts/arquivo.sh

docker compose up --build --detach powershell
docker compose exec powershell pwsh -NoLogo -NoProfile
docker compose exec powershell pwsh -NoLogo -NoProfile -File /workspace/powershell/scripts/arquivo.ps1

docker compose up --build --detach
docker compose ps
docker compose logs --follow
docker compose down
```

Scripts, testes, home, dados e módulos montados no host persistem após `down`,
`clean` e `restart`. Conteúdo gerado nos diretórios `home/`, `data/` e
`powershell/modules/` é ignorado pelo Git, salvo os READMEs de orientação.
`clean` não remove esses arquivos.

## Criar e instalar ferramentas

Crie/edite os scripts no host em `bash/scripts/` e `powershell/scripts/`, ou use
um editor instalado no container. Em Bash, ferramentas adicionais sem root
podem ser colocadas em `/home/sandbox/bin` (persistente). No PowerShell, módulos
podem ser instalados em `CurrentUser` no home persistente, ou os diretórios de
módulos em `powershell/modules/` podem ser usados. Pacotes de sistema adicionais
devem ser declarados no Dockerfile e a imagem reconstruída; não execute como root
para contornar o modelo de segurança.

Consulte [testing.md](testing.md) para lint, testes e formatação.
