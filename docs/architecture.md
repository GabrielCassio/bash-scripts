# Arquitetura do sandbox

Este repositório fornece dois ambientes locais de desenvolvimento para scripts
criados pelo usuário: Bash em Debian e PowerShell 7+ em Linux. Não inclui
exercícios, desafios, laboratórios, projetos demonstrativos ou scripts de
treinamento.

## Componentes e responsabilidades

| Caminho | Responsabilidade |
| --- | --- |
| `bash/scripts/`, `bash/tests/` | Arquivos Bash criados pelo usuário e testes Bats. |
| `powershell/scripts/`, `powershell/tests/` | Arquivos PowerShell criados pelo usuário e testes Pester. |
| `powershell/modules/` | Módulos PowerShell que o usuário escolhe manter no repositório. |
| `environments/docker/` | Imagens para os dois ambientes independentes. |
| `environments/scripts/` | Runner Pester e formatador PowerShell acionados explicitamente. |
| `compose.yaml`, `Makefile` | Serviços, volumes, redes e comandos de operação. |
| `docs/` | Instalação, uso, testes, depuração e solução de problemas. |

## Containers, volumes e runtime

Ambos os containers executam como usuários sem root. `SANDBOX_UID` e
`SANDBOX_GID` (padrão `1000:1000`) são passados à build e ao runtime para que os
arquivos editados pertençam ao usuário Linux do host. Defina esses valores no
ambiente antes de construir as imagens se os IDs forem diferentes.

Somente diretórios explícitos de scripts, testes, home, dados e módulos
PowerShell são bind-mounted read-write. Esses bind mounts persistem como arquivos
normais no host após parar/remover containers. Conteúdo gerado em `home/`, `data/`
e módulos baixados é ignorado pelo Git, preservando apenas os READMEs de
orientação. A raiz do container é somente leitura, com `/tmp` temporário.

Cada serviço está em uma rede bridge separada e não compartilha rede com o outro.
Não há portas publicadas nem socket Docker montado. Há conectividade de saída
para baixar dependências ou permitir ações explícitas do usuário. O ambiente não
é offline: código executado pode se comunicar com destinos externos.

## Inicialização explícita e limites

O entrypoint mantém o container ativo sem executar conteúdo do usuário. Os alvos
interativos iniciam o serviço e então abrem explicitamente o shell. A execução de
scripts requer `make ...-run SCRIPT=...` e é limitada ao diretório de scripts da
linguagem correspondente.

Read-only no filesystem raiz e mounts reduzidos limitam os efeitos colaterais,
mas Docker não é uma fronteira de segurança absoluta. Scripts podem alterar
arquivos nas pastas bind-mounted, usar a rede e explorar vulnerabilidades no
kernel/runtime. Não execute código hostil nem monte diretórios sensíveis.
