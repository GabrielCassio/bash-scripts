# Contribuição

Este repositório mantém a infraestrutura de um sandbox local para scripts
fornecidos pelo usuário. Não contribua com exercícios, desafios, laboratórios,
projetos demonstrativos ou scripts de treinamento.

## Preparação e comandos

Instale Docker Engine/Desktop com Compose v2, GNU Make e Python 3.9+ para os
testes do validador. Bash, PowerShell, linters e test runners executam nos
containers. Consulte [docs/installation.md](docs/installation.md).

Comandos usuais:

```sh
make bash
make powershell
make up
make bash-test
make powershell-test
make lint
make validate-repository
make repository-test
```

Consulte [docs/usage.md](docs/usage.md) e [docs/testing.md](docs/testing.md)
para detalhes e exceções.

## Escopo das alterações

Contribuições devem tratar de infraestrutura, Docker/Compose, Make, CI,
dependências de ferramentas, segurança, testes da infraestrutura ou documentação
de operação. Mantenha os containers independentes e não adicione conteúdo pessoal
de treinamento ao repositório.

Os diretórios `bash/scripts/`, `bash/tests/`, `powershell/scripts/`,
`powershell/tests/` e `powershell/modules/` são áreas bind-mounted do usuário.
Não edite ou remova arquivos pessoais que já existam nessas áreas. Não adicione
segredos, exemplos executáveis ou dados pessoais.

## Validação

Execute os checks relevantes:

```sh
make bash-test
make powershell-test
make lint
make validate-repository
make repository-test
```

Valide as alterações Docker com `docker compose config -q` e faça build dos
serviços afetados quando a conectividade permitir. Informe resultados reais e
limitações; não declare checks que não executou.

## Segurança e compatibilidade

Não eleve privilégios, publique portas, monte o socket Docker nem amplie bind
mounts sem necessidade documentada. Não afirme que Docker oferece isolamento
absoluto. Mudanças que afetam arquivos no host, redes, volumes, UID/GID, instalação
de módulos ou comandos Make devem atualizar a documentação correspondente.

PowerShell 7+ no container é Linux; não simule funcionalidades exclusivas de
Windows PowerShell 5.1. Preserve os códigos de saída dos scripts executados.
Mantenha commits focados e use mensagens concisas, preferencialmente
Conventional Commits.
