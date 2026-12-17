# Shell & PowerShell Laboratory

Um laboratório progressivo para estudar Bash e PowerShell por meio de exercícios,
comparações, laboratórios e projetos executados em ambientes reproduzíveis.

> **Status:** ambientes isolados e verificações de qualidade em implementação.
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

1. **Arquitetura:** definir a estrutura e as responsabilidades do repositório.
2. **Infraestrutura:** preparar ambientes Docker independentes e comandos comuns.
3. **Qualidade:** configurar análise estática, testes e integração contínua.
4. **Governança:** documentar contribuição, segurança e templates do GitHub.
5. **Conteúdo didático:** construir fundamentos e exercícios equivalentes.
6. **Prática aplicada:** adicionar laboratórios e projetos graduais.
7. **Validação:** testar ambientes, fluxos, links e documentação.

As fases serão implementadas e validadas incrementalmente; a estrutura planejada
não implica que componentes ainda não listados estejam disponíveis.

## Acompanhamento

O acompanhamento será manual e baseado em checklists Markdown por módulo.
Consulte [docs/architecture.md](docs/architecture.md) para as convenções
definidas nesta fase. Os guias de uso e contribuição serão adicionados nas
respectivas fases.
