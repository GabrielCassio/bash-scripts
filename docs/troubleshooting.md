# Solução de problemas

## `docker compose` ou Docker daemon não encontrado

Confirme que Docker Engine/Desktop está instalado e ativo e que o plugin
Compose v2 responde a `docker compose version`. O Makefile não instala Docker.

## Falha de permissão ao editar arquivos Linux

Defina `SANDBOX_UID` e `SANDBOX_GID` com os IDs do usuário host antes de construir:

```sh
export SANDBOX_UID="$(id -u)"
export SANDBOX_GID="$(id -g)"
make up
```

Se os valores mudarem, as imagens devem ser reconstruídas (`make restart`). Em
Windows/macOS, bind mounts passam pela VM do Docker Desktop; use os diretórios
compartilhados configurados pelo produto.

## PowerShell Gallery, proxy ou certificados

O build instala Pester e PSScriptAnalyzer pela PowerShell Gallery. Verifique DNS,
conectividade HTTPS, certificados e proxy do Docker daemon. O Dockerfile não
desativa validação TLS nem ignora falhas de instalação. Reconstrua com
`docker compose build --no-cache powershell` após corrigir a rede.

## Serviço não inicia / terminal não abre

Veja `make ps` e `make logs`. Um serviço precisa estar em execução antes de
`docker compose exec`; `make bash`/`make powershell` iniciam o serviço antes de
abrir o terminal. Para recriar containers, use `make restart`.

## `make ...-run` recusa o arquivo

`SCRIPT` deve ser um caminho relativo, sem componentes `..`, sob a pasta de
scripts da linguagem e com extensão `.sh` ou `.ps1`. Confirme que o arquivo
existe no host e não é um symlink para fora da pasta permitida.

## Testes dizem que não há arquivos

Os targets de teste ignoram diretórios sem testes. Use arquivos `*.bats` em
`bash/tests/` ou `*.Tests.ps1` em `powershell/tests/`. Um alvo vazio não é erro.

## Diferenças entre PowerShell 7+ Linux e Windows

O container usa Linux. Caminhos, permissões, processos, serviços Windows,
registro e módulos que dependem de APIs Windows não são emulados. Para scripts
que exigem esses recursos, use um host Windows compatível com PowerShell 7+ ou
Windows PowerShell 5.1 e valide separadamente.
