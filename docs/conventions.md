# Convenções do repositório

## Nomes e identificadores

- Use nomes descritivos em `kebab-case` para documentos, scripts e laboratórios.
- Identifique exercícios com um prefixo de linguagem e número estável de módulo,
  por exemplo `BAS-01` para Bash e `PS-01` para PowerShell.
- Reutilize o identificador em enunciado, solução e testes associados.
- Não crie diretórios ou arquivos vazios como placeholders.

## Organização do conteúdo

- Mantenha teoria, enunciado, solução de referência e testes em arquivos ou
  diretórios distintos.
- Um exercício deve conter objetivo, contexto, instruções, requisitos,
  restrições, critérios de aceitação, conceitos, dicas graduais, validação e
  referências.
- Um laboratório/projeto deve documentar cenário, objetivos, pré-requisitos,
  ambiente, procedimentos, resultado esperado, testes e segurança.
- Quando um tema for comparável, use objetivos e critérios equivalentes nas
  trilhas Bash e PowerShell. Documente limites de plataforma sem forçar uma
  equivalência incorreta.

## Scripts e exemplos

- Indique versão mínima de linguagem e sistema operacional compatível.
- Documente propósito, parâmetros/entradas, saída, efeitos colaterais e
  execução de testes.
- Prefira os caminhos de dados no volume `/lab-data`; não altere o host nem
  diretórios do sistema como efeito implícito.
- Valide entradas, trate erros e evite comandos destrutivos por padrão.
- Não inclua segredos, credenciais, dados pessoais ou valores que pareçam reais.

## Qualidade

- Bash: ShellCheck, shfmt e testes Bats.
- PowerShell 7+: PSScriptAnalyzer e testes Pester.
- Conteúdo transversal: `make validate-repository` e `make repository-test`.
- Faça mudanças focadas e preserve testes não relacionados.

Os comandos e procedimentos estão detalhados em
[testing.md](testing.md) e [CONTRIBUTING.md](../CONTRIBUTING.md).
