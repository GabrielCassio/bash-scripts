# Instruções para Copilot

## Finalidade

- Este repositório é infraestrutura para uma sandbox local de scripts criados
  pelo usuário, não uma plataforma educacional.
- Não crie exercícios, desafios, laboratórios, projetos demonstrativos, scripts
  de treinamento ou soluções de exemplo.
- Leia `README.md`, `docs/architecture.md`, `docs/installation.md`,
  `docs/usage.md` e `docs/testing.md` antes de alterar ambiente, comandos ou
  comportamento.

## Arquitetura

- Mantenha serviços Bash e PowerShell independentes; PowerShell usa Linux e
  PowerShell 7+. Não simule recursos exclusivos do Windows.
- Preserve os bind mounts de escopo restrito para scripts/testes do usuário,
  volumes de home/dados persistentes, usuário sem root e filesystem somente
  leitura.
- Não publique portas, não monte o socket Docker e não use modo privilegiado.
- Não amplie mounts para expor arquivos sensíveis do host. Documente explicitamente
  riscos de rede e de arquivos montados: containers Docker não são isolamento
  absoluto.
- Não execute arquivos do usuário durante o startup. Execução deve ocorrer após
  comando explícito e propagar o exit code.
- `make clean` não pode apagar arquivos do usuário nem volumes persistentes.

## Alterações e documentação

- Preserve scripts pessoais existentes; não sobrescreva ou remova arquivos nas
  pastas `bash/scripts/`, `bash/tests/`, `powershell/scripts/`,
  `powershell/tests/` ou `powershell/modules/`.
- Mantenha nomes descritivos em `kebab-case`, evite diretórios/placeholders
  vazios e adicione apenas auxiliares necessários à infraestrutura.
- Mantenha comandos e versões consistentes entre Dockerfiles, Compose, Makefile
  e documentação.
- Atualize documentação para mudanças de mounts, permissões, dependências,
  isolamento, comandos ou compatibilidade.
- Não declare validações que não foram executadas.

## Segurança e qualidade

- Não inclua credenciais, tokens, senhas, chaves, dados pessoais ou segredos.
- Evite efeitos destrutivos e explique os riscos de comandos que alterem arquivos
  do host. Valide o caminho de scripts explicitamente executados.
- Justifique dependências novas e consulte advisories antes de adicioná-las.
- Use `make bash-test`, `make powershell-test`, `make lint`,
  `make validate-repository` e `make repository-test` conforme o escopo.
- Não enfraqueça testes ou lint para contornar falhas; preserve a independência
  dos dois ambientes.
- Siga `CONTRIBUTING.md`, templates aplicáveis e mensagens de commit curtas,
  preferencialmente Conventional Commits.
