# Convenções do repositório

- O conteúdo executável das pastas de trabalho pertence ao usuário. Não adicione
  exemplos, treinamento, exercícios, desafios ou demonstrações.
- Mantenha separado Bash (`bash/`) e PowerShell (`powershell/`), com PowerShell
  7+ no container Linux.
- Use nomes descritivos em `kebab-case` para documentos e auxiliares de
  infraestrutura.
- Não crie diretórios vazios ou placeholders sem utilidade operacional.
- Limite os bind mounts aos diretórios de scripts, testes e módulos documentados.
- Preserve arquivos pessoais existentes; a automação não deve recriá-los,
  removê-los ou formatá-los implicitamente.
- Documente mudanças de dependências, permissões, caminhos, volumes e operações
  que escrevem no host.
- Execute os comandos de qualidade descritos em [testing.md](testing.md) e
  preserve os códigos de saída dos processos e testes.
