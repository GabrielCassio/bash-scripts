# Shell & PowerShell Sandbox

Um ambiente local e isolado para criar, executar, testar, depurar e experimentar
scripts Bash e PowerShell. Este repositório fornece infraestrutura e ferramentas;
os scripts são criados exclusivamente por você.

> **Não é uma plataforma educacional:** não fornecemos exercícios, desafios,
> laboratórios, projetos demonstrativos ou scripts de treinamento.

## Tecnologias

- Docker Engine ou Docker Desktop com Docker Compose v2.
- GNU Make para os atalhos; Python 3.9+ apenas para a validação do repositório.
- Debian estável com Bash, ferramentas GNU, ShellCheck, shfmt e Bats.
- Imagem oficial PowerShell 7+ com Git, ferramentas de diagnóstico, Pester e
  PSScriptAnalyzer.

## Pré-requisitos e instalação

Instale Docker Compose v2 e GNU Make. Consulte
[docs/installation.md](docs/installation.md) para instruções por sistema
operacional. Para compatibilizar permissões de arquivos em Linux/WSL, defina
`SANDBOX_UID` e `SANDBOX_GID` com seus IDs (o padrão é `1000:1000`).

## Uso rápido

```sh
make bash          # abre o terminal Bash
make powershell    # abre o terminal PowerShell
make up            # inicia ambos em segundo plano
make ps
make down
```

Crie seus próprios arquivos em `bash/scripts/` ou `powershell/scripts/`; eles
ficam no host e persistem. Os containers não executam scripts automaticamente.
Execute um arquivo explicitamente:

```sh
make bash-run SCRIPT=meu-script.sh
make powershell-run SCRIPT=meu-script.ps1
```

Os caminhos devem ser relativos a seus respectivos diretórios de scripts e usar
a extensão correta. A validação impede caminhos absolutos e travessia para fora
da pasta.

## Testes e análise

```sh
make bash-test
make powershell-test
make lint
make validate-repository
make repository-test
```

Os alvos de testes não falham se não houver testes do usuário. Consulte
[docs/usage.md](docs/usage.md) e [docs/testing.md](docs/testing.md) para todos os
comandos.

## Arquitetura e segurança

Os serviços `bash` e `powershell` são independentes, executam como usuário sem
root, usam filesystem raiz somente leitura e recebem diretórios próprios de
scripts, testes, home e dados por bind mounts editáveis do host; PowerShell
também recebe um diretório de módulos. Esses diretórios persistem no host.
Serviços têm redes separadas e nenhuma porta publicada. Docker limita o
ambiente, mas não é isolamento absoluto; comandos arbitrários podem acessar a
rede externa e dados montados no container. Revise cuidadosamente os arquivos e
comandos executados.

Consulte [docs/architecture.md](docs/architecture.md),
[docs/debugging.md](docs/debugging.md) e
[docs/troubleshooting.md](docs/troubleshooting.md).

## Governança

Leia [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) e
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). As instruções do Copilot estão em
`.github/copilot-instructions.md`.
