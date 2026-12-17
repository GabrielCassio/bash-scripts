# Instalação

## Requisitos

- Docker Engine ou Docker Desktop com Docker Compose v2.
- GNU Make para os comandos curtos.
- Python 3.9+ apenas para `make validate-repository` e `make repository-test`.
- Conectividade à Internet durante os builds para obter imagens, pacotes Debian e
  módulos PowerShell Gallery.

Bash, PowerShell, Git, ShellCheck, shfmt, Bats, Pester e PSScriptAnalyzer são
fornecidos pelos containers; não precisam estar instalados no host.

## Linux

Instale Docker Engine seguindo a documentação da distribuição e do projeto
Docker, incluindo o plugin Compose. Instale GNU Make pelo gerenciador da
distribuição. Não adicione o usuário ao grupo `docker` sem compreender que esse
grupo concede privilégios equivalentes a root no host.

Para mapear propriedade de arquivos no bind mount, use os IDs do usuário:

```sh
export SANDBOX_UID="$(id -u)"
export SANDBOX_GID="$(id -g)"
make up
```

## Windows

Instale Docker Desktop com backend WSL 2 e GNU Make em uma distribuição WSL. Use
o repositório dentro do filesystem Linux da distribuição para obter
comportamento consistente de permissões e bind mounts. Dentro do WSL, exporte
`SANDBOX_UID` e `SANDBOX_GID` como no exemplo Linux.

PowerShell 7 no container Linux não fornece cmdlets nem APIs exclusivas do
Windows. Para comportamento específico do Windows, use PowerShell 7 instalado no
Windows ou Windows PowerShell 5.1 fora deste sandbox; não é simulado no
container.

## macOS

Instale Docker Desktop e GNU Make. Docker Desktop executa os containers em uma
VM Linux; diretórios montados devem estar habilitados para compartilhamento nos
ajustes do Docker Desktop. `SANDBOX_UID` e `SANDBOX_GID` usam o padrão `1000:1000`
se não forem definidos.

## Primeiro uso

Na raiz do repositório:

```sh
make up
make ps
make down
```

O primeiro build precisa baixar imagens e ferramentas. O build PowerShell exige
acesso à PowerShell Gallery; falhas de DNS/proxy/firewall devem ser resolvidas
na rede do host antes de reconstruir. Veja [troubleshooting.md](troubleshooting.md).
