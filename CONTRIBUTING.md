# Guia de contribuição

Obrigado por ajudar a desenvolver o Shell & PowerShell Laboratory. As
contribuições devem manter o conteúdo didático, reprodutível, seguro e acessível
para quem está aprendendo.

## Preparar o ambiente

Instale Docker Engine ou Docker Desktop com Compose v2 e GNU Make. Python 3.9+
também é necessário para validar links e executar os testes do validador.
Bash, PowerShell, ShellCheck, shfmt, Bats, Pester e PSScriptAnalyzer são
executados nos containers e não precisam ser instalados globalmente.

Consulte [docs/environment-setup.md](docs/environment-setup.md) para detalhes
de plataforma. Construa e acesse cada ambiente quando necessário:

```sh
make bash-up
make bash-shell
make powershell-up
make powershell-shell
```

Os ambientes são independentes. O código do repositório é montado como somente
leitura; os dados de laboratório devem ficar em `/lab-data`. Os comandos
`make bash-format` e `make powershell-format` são exceções intencionais: montam
o repositório com escrita usando o UID/GID do host.

## Executar verificações

Antes de abrir um Pull Request, execute as verificações relevantes:

```sh
make bash-ci
make powershell-ci
make validate-repository
make repository-test
```

Se editar formatação, execute também `make bash-format-check`. Os comandos e seus
escopos estão descritos em [docs/testing.md](docs/testing.md). Não declare
verificações que não executou; informe limitações do ambiente no Pull Request.

## Propor exercícios

Abra uma Issue usando o formulário de solicitação de exercício. Inclua linguagem,
módulo, dificuldade, objetivo e conceitos. Para um exercício novo:

- Escolha um identificador estável e único, como `BAS-01` ou `PS-01`.
- Escreva o enunciado em Markdown com objetivo, contexto, requisitos, restrições,
  critérios de aceitação, conceitos, dicas progressivas, validação e referências.
- Mantenha a solução em área separada, vinculada ao mesmo identificador; não
  revele a resposta no enunciado ou nas dicas.
- Proponha um equivalente na outra linguagem quando o conceito for comparável.
  Registre diferenças de plataforma em vez de fingir equivalência.
- Inclua testes para scripts de solução e documente como executá-los.

Use `.github/PULL_REQUEST_TEMPLATE/exercise.md` ao enviar o exercício.

## Propor laboratórios

Use o formulário de proposta de laboratório antes de começar trabalho amplo.
Cada laboratório deve explicar cenário, objetivos, pré-requisitos, ferramentas,
ambiente de execução, requisitos, procedimentos, implementação esperada e testes.
Laboratórios que abordem cybersecurity devem operar somente em sistemas locais,
simulados ou explicitamente autorizados. Não inclua alvos públicos, credenciais,
dados pessoais ou instruções que incentivem atividade não autorizada.

Use `.github/PULL_REQUEST_TEMPLATE/lab.md` para submeter a contribuição.

## Adicionar soluções

Soluções são material de referência, não conteúdo do enunciado. Guarde-as nos
diretórios de soluções da respectiva linguagem e preserve o identificador do
exercício. Documente versões de linguagem e dependências, forneça testes
reprodutíveis e não exija privilégios administrativos. Scripts devem limitar
alterações aos dados temporários ou ao volume `/lab-data`.

## Atualizar referências

Prefira documentação oficial, padrões publicados e fontes técnicas reconhecidas.
Verifique se o recurso existe, está acessível e sustenta a afirmação citada.
Inclua o título, a organização/autoria e o URL canônico; indique uma data de
acesso para páginas sujeitas a alterações. Não invente referências nem reproduza
trechos extensos protegidos por direitos autorais.

## Padrões de código e nomenclatura

- Mantenha Bash e PowerShell em trilhas próprias; PowerShell tem como base a
  versão 7+.
- Use nomes descritivos em `kebab-case` para materiais e scripts. Prefixe
  exercícios pelo identificador da linguagem e pelo número do módulo.
- Use ShellCheck, shfmt e Bats para Bash; use PSScriptAnalyzer e Pester para
  PowerShell.
- Prefira a biblioteca padrão e evite dependências novas sem justificativa.
- Forneça documentação mínima para todo script: propósito, uso, entradas,
  efeitos colaterais, compatibilidade e execução de testes.
- Nunca adicione segredos, tokens, senhas, dados pessoais, arquivos temporários
  ou artefatos de execução.
- Não crie diretórios ou placeholders vazios.

## Commits e Pull Requests

Use mensagens curtas no imperativo, de preferência no formato Conventional
Commits (por exemplo, `docs: add contribution guide` ou
`test: cover argument validation`). Mantenha cada Pull Request focado.

1. Abra ou referencie uma Issue para alterações de conteúdo ou escopo amplo.
2. Descreva motivação, alterações, compatibilidade e limitações.
3. Execute as verificações relevantes e informe os resultados reais.
4. Preencha o template aplicável e revise documentação, segurança e diff.
5. Responda aos comentários de revisão e atualize os testes/documentação conforme
   necessário.

Uma contribuição é revisável quando os critérios de aceitação estão claros,
instruções e referências podem ser verificadas, os testes passam ou as limitações
estão justificadas, e os efeitos no host são seguros e documentados.

Para detalhes, consulte [docs/contribution-guide.md](docs/contribution-guide.md),
[docs/conventions.md](docs/conventions.md) e
[docs/testing.md](docs/testing.md).
