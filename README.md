# Shell & PowerShell Laboratory

Um laboratório progressivo para estudar Bash e PowerShell por meio de exercícios,
comparações, laboratórios e projetos executados em ambientes reproduzíveis.

> **Status:** arquitetura, ambientes e governança implementados. A qualidade está
> configurada, com validação PowerShell/GitHub Actions ainda pendente.
> Consulte [docs/testing.md](docs/testing.md) para os comandos disponíveis.

## Objetivos

- Aprender Bash e PowerShell 7+ em trilhas independentes, com exercícios
  equivalentes quando os conceitos permitirem comparação.
- Praticar em containers isolados, sem executar atividades de laboratório
  diretamente no sistema hospedeiro.
- Desenvolver automações com documentação, testes e segurança como requisitos.

## Arquitetura

A organização proposta, as responsabilidades de cada área e as decisões da
primeira fase estão documentadas em [docs/architecture.md](docs/architecture.md).
Consulte [docs/environment-setup.md](docs/environment-setup.md) para iniciar e
acessar os ambientes isolados, e [docs/testing.md](docs/testing.md) para executar
os testes e verificações de qualidade.

```text
conteúdo didático ──> laboratórios e projetos
        │                       │
        └── Bash / PowerShell ──┘
                    │
          ambientes isolados
                    │
       testes e validação estática
```

## Roadmap de implementação

1. **Concluído — Arquitetura:** estrutura e responsabilidades do repositório.
2. **Concluído — Infraestrutura:** ambientes Docker independentes e comandos comuns.
3. **Implementado — Qualidade:** ferramentas, testes básicos e workflows; a execução
   de Actions pode depender de aprovação do mantenedor e o build PowerShell exige
   acesso à PowerShell Gallery.
4. **Concluído — Governança:** guias, políticas e templates do GitHub.
5. **Próximo — Conteúdo didático:** fundamentos e exercícios equivalentes.
6. **Pendente — Prática aplicada:** laboratórios e projetos graduais.
7. **Pendente — Validação final:** ambientes, fluxos, links e documentação.

As fases são implementadas e validadas incrementalmente; a estrutura planejada
não implica que componentes ainda não listados estejam disponíveis. Consulte
[CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) e
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) para colaborar com o projeto.

## Acompanhamento

O acompanhamento é manual, com checklists Markdown planejados por módulo.
Consulte [docs/architecture.md](docs/architecture.md) para a arquitetura,
[docs/contribution-guide.md](docs/contribution-guide.md) para o fluxo de revisão
e [docs/conventions.md](docs/conventions.md) para padrões de conteúdo.
