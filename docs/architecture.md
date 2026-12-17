# Arquitetura do Shell & PowerShell Laboratory

## Escopo e status

O repositório partiu de um README mínimo e de uma licença MIT, sem scripts,
dependências, testes, containers ou workflows de qualidade. A estrutura e as
fronteiras abaixo foram definidas na fase de arquitetura e orientam as próximas
implementações. A árvore é o destino arquitetural, não uma afirmação de que
todos os arquivos já existem.

## Estrutura proposta

```text
.
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── Makefile
├── compose.yaml
├── docs/
│   ├── architecture.md
│   ├── learning-path.md
│   ├── environment-setup.md
│   ├── conventions.md
│   ├── debugging.md
│   ├── testing.md
│   ├── contribution-guide.md
│   └── references.md
├── bash/
│   ├── README.md
│   ├── fundamentals/
│   ├── intermediate/
│   ├── advanced/
│   ├── challenges/
│   └── solutions/
├── powershell/
│   ├── README.md
│   ├── fundamentals/
│   ├── intermediate/
│   ├── advanced/
│   ├── challenges/
│   └── solutions/
├── comparative/
│   ├── README.md
│   ├── variables/
│   ├── conditionals/
│   ├── loops/
│   ├── functions/
│   ├── files/
│   ├── processes/
│   ├── pipelines/
│   └── error-handling/
├── labs/
│   ├── filesystem/
│   ├── process-management/
│   ├── networking/
│   ├── system-administration/
│   ├── data-processing/
│   ├── api-integration/
│   ├── devops/
│   └── cybersecurity/
├── projects/
│   ├── beginner/
│   ├── intermediate/
│   └── advanced/
├── environments/
│   ├── docker/
│   │   ├── bash/
│   │   └── powershell/
│   └── scripts/
├── tests/
│   ├── bash/
│   └── powershell/
└── .github/
    ├── copilot-instructions.md
    ├── workflows/
    ├── ISSUE_TEMPLATE/
    ├── PULL_REQUEST_TEMPLATE.md
    └── PULL_REQUEST_TEMPLATE/
```

Diretórios de conteúdo só serão criados junto de material útil; não serão
adicionados arquivos vazios para materializar a árvore. Cada módulo poderá
organizar seus tópicos em arquivos Markdown e scripts nomeados por identificador
estável, por exemplo `BAS-01-variables.md`. Exercícios terão enunciados separados
de implementações de referência, com a mesma convenção de identificador nas
trilhas correspondentes.

## Responsabilidades e limites

- `bash/` e `powershell/` são trilhas independentes. Material de uma linguagem
  não depende da execução da outra.
- `comparative/` explica diferenças conceituais e vincula exemplos equivalentes,
  sem duplicar o conteúdo completo dos módulos.
- `labs/` contém atividades guiadas com escopo, pré-requisitos, testes e limites
  de segurança explícitos. Atividades de cybersecurity serão restritas a alvos
  locais/simulados e ambientes controlados e autorizados.
- `projects/` reúne entregas progressivas com critérios de aceitação e sugestões
  de extensão; projetos não substituem os módulos fundamentais.
- `environments/` contém definições e scripts de execução dos ambientes.
  `compose.yaml` e `Makefile` serão as interfaces padronizadas na raiz.
- `tests/` valida scripts e exemplos. As ferramentas específicas de cada
  linguagem serão executadas no ambiente correspondente, não presumidas no host.
- `docs/` concentra guias transversais; instruções específicas permanecem junto
  ao conteúdo ao qual se referem.
- `.github/` contém instruções de contribuição assistida, templates e automação
  de validação, sem guardar código didático ou soluções.

## Decisões arquiteturais

| Decisão | Diretriz | Motivo |
| --- | --- | --- |
| Bash e PowerShell separados | Manter árvores, testes e comandos próprios por linguagem. | Evita acoplamento e torna explícita a progressão de cada trilha. |
| PowerShell 7+ | Usar PowerShell multiplataforma como versão principal e documentar diferenças relevantes do Windows PowerShell 5.1. | Define uma base consistente em Linux, macOS e Windows. |
| Soluções separadas | Publicar soluções fora dos enunciados e ligá-las pelo identificador do exercício. | Preserva a prática antes da consulta à resposta. |
| Execução isolada | Usar containers Linux independentes para Bash e PowerShell, com código montado como volume e testes executados no container apropriado. | Reduz dependências globais e limita efeitos colaterais no host. |
| Segurança por padrão | Operar nos dados de laboratório; exigir autorização e ambiente controlado para práticas de segurança. | Evita alterações acidentais e mantém atividades de cybersecurity defensivas e autorizadas. |
| Validação por linguagem | Usar ShellCheck, shfmt e Bats-core no fluxo Bash; Pester e PSScriptAnalyzer no fluxo PowerShell. | Combina análise estática, formatação e testes nativos a cada ecossistema. |
| Progresso sem serviço | Manter checklists Markdown versionados por módulo. | Permite acompanhamento simples, local e sem banco de dados externo. |
| Conteúdo incremental | Adicionar diretórios e arquivos somente quando houver conteúdo documentado e validável. | Evita uma estrutura superficial ou composta por placeholders. |

## Contrato mínimo de conteúdo

Um exercício deve apresentar identificador, objetivo, contexto, instruções,
requisitos, restrições, critérios de aceitação, conceitos, dicas progressivas,
validação e referências. A solução de referência deve ficar separada e ter
testes. Um laboratório ou projeto deve documentar cenário, objetivos,
pré-requisitos, ambiente, procedimentos, resultado esperado, testes e segurança.
As equivalências entre linguagens serão mantidas quando o conceito for
comparável; diferenças de plataforma serão declaradas em vez de escondidas.

## Sequência e critérios de passagem

1. **Arquitetura (concluída):** confirmar escopo, árvore e fronteiras antes de
   criar a infraestrutura.
2. **Infraestrutura (implementada):** iniciar e encerrar cada container
   independentemente, executar comandos e verificar que o código é somente para
   leitura e que os volumes de dados persistem.
3. **Qualidade (implementada, validação externa pendente):** configurar análise
   estática, testes básicos e workflows independentes para Bash, PowerShell e
   validação do repositório. A execução no GitHub pode exigir aprovação do
   mantenedor; o PowerShell Gallery precisa estar acessível para construir o
   container.
4. **Governança (implementada):** manter políticas, formulários, templates e
   guias alinhados com os comandos e o escopo efetivamente disponíveis.
5. **Conteúdo:** começar pelos fundamentos; cada exemplo executável deve ter
   documentação e validação antes de ampliar a trilha.
6. **Laboratórios e projetos:** adicionar apenas cenários isolados e verificáveis.
7. **Revisão final:** executar testes, validar containers e workflows e conferir
   links, referências e consistência documental.

Uma fase não deve ser declarada concluída até que seus critérios tenham sido
verificados. Os dois containers foram construídos e exercitados localmente. Bash,
testes do validador, configuração Compose e arquivos de workflow foram validados;
a execução PowerShell ainda depende de acesso à PowerShell Gallery e aprovação
das execuções de Actions no repositório.
