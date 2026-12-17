# Política de segurança

## Reportar uma vulnerabilidade

Não publique vulnerabilidades, credenciais expostas ou detalhes exploráveis em
Issues, Pull Requests ou discussões públicas. Use a opção privada **Report a
vulnerability** na aba **Security** deste repositório. Se essa opção não estiver
disponível, contate os mantenedores em privado pelo canal de contato exibido na
página do repositório e solicite um meio seguro de comunicação.

Informe a versão ou commit afetado, o impacto observado, os passos mínimos para
reprodução em um ambiente controlado e uma forma segura de contato para
esclarecimentos. Não inclua segredos ativos ou dados de terceiros; redija-os e
revogue credenciais expostas imediatamente.

Os mantenedores confirmarão o recebimento assim que possível, avaliarão o
impacto e coordenarão uma correção e divulgação responsável. Não há prazo de
resposta garantido neste momento.

## Práticas de segurança do sandbox

- Revise scripts e comandos antes de executá-los. Um container não é uma fronteira
  de segurança absoluta.
- O container pode acessar a rede externa e modificar arquivos nos diretórios do
  usuário montados read-write.
- Não monte diretórios sensíveis, não publique portas nem use modo privilegiado.
- Não execute código hostil e não monte o socket Docker.
- Não inclua senhas, tokens, chaves, dados pessoais ou informações
  identificáveis em código, Issues ou logs.
- Valide os caminhos usados pelos comandos que executam scripts e limite
  alterações aos diretórios explicitamente montados.
- Dependências e imagens devem ser justificadas, atualizadas e avaliadas antes
  de serem adicionadas ou alteradas.

Consulte [docs/architecture.md](docs/architecture.md) para os limites dos
containers e [CONTRIBUTING.md](CONTRIBUTING.md) para critérios de contribuição.
