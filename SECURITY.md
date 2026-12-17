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

## Práticas de segurança do laboratório

- Execute exemplos somente em containers e dados de laboratório, salvo quando a
  atividade exigir explicitamente outro ambiente controlado.
- Não execute comandos destrutivos no host; revise comandos antes de executá-los.
- Atividades de cybersecurity devem usar alvos locais/simulados ou sistemas com
  autorização explícita.
- Não inclua senhas, tokens, chaves, dados pessoais ou informações
  identificáveis em código, Issues, logs ou exemplos.
- Scripts e soluções devem validar entradas e limitar efeitos colaterais ao
  escopo documentado.
- Dependências e imagens devem ser justificadas, atualizadas e avaliadas antes
  de serem adicionadas ou alteradas.

Consulte [docs/environment-setup.md](docs/environment-setup.md) para os limites
dos containers e [CONTRIBUTING.md](CONTRIBUTING.md) para os critérios de
contribuição.
