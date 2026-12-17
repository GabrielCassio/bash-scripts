# Depuração

## Bash

- Use `bash -x --noprofile --norc script.sh` para rastrear expansões/comandos;
  evite registrar valores que possam conter segredos.
- `set -u` e `set -o pipefail` podem ajudar a revelar erros, mas avalie seus
  efeitos no script antes de adotá-los globalmente.
- Use `shellcheck script.sh` para localizar problemas estáticos.
- Use `bash -n script.sh` para validar sintaxe sem executar o arquivo.
- Consulte `command -v`, `type`, `which`, `ps`, `ip`, `ss`, `curl` e `git` para
  inspecionar ambiente/processos/rede.

## PowerShell

- Use `Set-PSDebug -Trace 1` temporariamente e desative com
  `Set-PSDebug -Trace 0` ao concluir.
- Use `$Error[0] | Format-List * -Force`, `$PSVersionTable` e `Get-Command` para
  inspecionar erros, versão e comandos disponíveis.
- Rode `Invoke-ScriptAnalyzer -Path ./arquivo.ps1` para análise estática.
- Use `Invoke-Pester -Path ./tests` para testes.
- Para cmdlets que suportam `-ErrorAction`, `-ErrorVariable` e `-Verbose` podem
  fornecer detalhes adicionais.

## Containers

Use `make ps`, `make logs`, `docker compose exec <serviço> id` e
`docker compose exec <serviço> env` para inspecionar estado e identidade.
`docker inspect` pode mostrar mounts, redes e configurações do container. Não
publique saídas de ambiente sem revisar se contêm dados sensíveis.

Os testes de ferramentas não são testes de scripts do usuário: coloque seus
próprios arquivos `*.bats` ou `*.Tests.ps1` nos respectivos diretórios de testes.
