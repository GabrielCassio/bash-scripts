# Configuração dos ambientes

## Pré-requisitos

- Docker Engine ou Docker Desktop com suporte a Docker Compose v2.
- GNU Make para usar os comandos abreviados deste guia.

Docker Desktop oferece suporte a Windows e macOS; no Windows, use o backend WSL 2
para trabalhar com os arquivos do repositório. Linux pode usar Docker Engine.
Não é necessário instalar Bash ou PowerShell globalmente no host para executar
os shells dos containers. Os comandos `make` abaixo requerem GNU Make no host;
alternativamente, use os comandos `docker compose` equivalentes.

## Imagens e isolamento

O serviço `bash` é construído sobre `debian:bookworm-slim`, que fornece Bash. O
serviço `powershell` usa a imagem oficial
`mcr.microsoft.com/powershell:lts-ubuntu-22.04`. Cada ambiente é construído e
iniciado separadamente. Ambas as imagens base são fixadas por digest para evitar
mudanças silenciosas; atualize os digests deliberadamente e reconstrua/valide
ambas as imagens ao adotar atualizações de segurança ou versão.

Ambos executam como UID/GID sem privilégios, não recebem capabilities Linux, não
podem elevar privilégios e usam filesystem raiz somente leitura. O repositório
é montado em `/workspace` somente para leitura; arquivos temporários podem ser
escritos em `/tmp`. Cada ambiente possui seu próprio volume Docker persistente
montado em `/lab-data`, destinado aos dados de exercícios. Eles também pertencem
a redes Docker separadas: os containers não se comunicam diretamente entre si,
embora cada ambiente possa acessar serviços externos necessários aos
laboratórios. Os dados dos volumes não são visíveis como arquivos normais no
repositório do host.

## Comandos

Na raiz do repositório:

| Ação | Make | Docker Compose |
| --- | --- | --- |
| Construir e iniciar Bash | `make bash-up` | `docker compose up --build --detach bash` |
| Abrir Bash | `make bash-shell` | `docker compose exec bash bash --noprofile --norc -i` |
| Parar Bash | `make bash-down` | `docker compose stop bash` |
| Construir e iniciar PowerShell | `make powershell-up` | `docker compose up --build --detach powershell` |
| Abrir PowerShell | `make powershell-shell` | `docker compose exec powershell pwsh -NoLogo -NoProfile` |
| Parar PowerShell | `make powershell-down` | `docker compose stop powershell` |
| Parar ambos | `make down` | `docker compose down` |

`docker compose down` preserva os volumes de dados, inclusive após parar os
serviços. Remover os volumes apaga permanentemente os dados persistidos; não
execute `docker compose down --volumes` se quiser preservá-los.

## Ferramentas de qualidade

O container Bash inclui ShellCheck, shfmt e Bats. O container PowerShell instala
Pester 5.7.1 e PSScriptAnalyzer 1.24.0 durante o build, exigindo acesso à
PowerShell Gallery. Consulte [testing.md](testing.md) para os comandos de
análise, formatação e testes.
