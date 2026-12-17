# Instruções para Copilot

## Arquitetura e escopo

- Leia `README.md`, `docs/architecture.md`, `docs/environment-setup.md` e
  `docs/testing.md` antes de alterar estrutura, comandos ou ambientes.
- Bash e PowerShell são trilhas independentes; PowerShell 7+ é a versão de
  referência. Registre diferenças de Windows PowerShell 5.1 quando relevantes.
- Mantenha conteúdo didático nas áreas correspondentes (`bash/`,
  `powershell/`, `comparative/`, `labs/` e `projects/`). Não misture soluções com
  enunciados.
- Crie somente diretórios com conteúdo útil. Não adicione placeholders vazios.

## Nomenclatura e organização didática

- Use nomes de arquivo descritivos em `kebab-case`.
- Atribua aos exercícios identificadores estáveis e exclusivos, com prefixo de
  linguagem e número de módulo (por exemplo, `BAS-01` e `PS-01`). Use o mesmo
  identificador para exercício equivalente e solução correspondente.
- Um enunciado deve conter objetivo, contexto, instruções, requisitos,
  restrições, critérios de aceitação, conceitos, dicas progressivas, validação
  e referências verificáveis.
- Quando um conceito puder ser comparado entre as linguagens, mantenha objetivos
  e critérios equivalentes; documente diferenças inevitáveis de plataforma.
- Soluções devem permanecer em diretórios próprios, ter testes e não revelar a
  resposta no enunciado.

## Documentação e referências

- Documente cada script: propósito, parâmetros/entradas, resultado, efeitos
  colaterais, compatibilidade e testes.
- Mantenha comandos e versões documentados consistentes com Dockerfiles, Compose
  e Makefile; não afirme que comandos foram validados sem executá-los.
- Prefira fontes oficiais e URLs verificáveis. Não invente referências e não
  copie material protegido extensamente.
- Atualize a documentação relacionada a qualquer mudança de comportamento.

## Segurança

- Execute e documente atividades no escopo do container e do volume `/lab-data`;
  não modifique o host nem solicite privilégios sem necessidade justificada.
- Não inclua credenciais, tokens, senhas, chaves, dados pessoais ou segredos em
  exemplos, testes, documentação ou logs.
- Cybersecurity é restrita a ambientes locais/simulados e sistemas autorizados.
- Valide entradas, evite operações destrutivas e explique riscos e efeitos
  colaterais.
- Evite dependências novas; quando necessárias, justifique-as e verifique
  advisories antes de adicioná-las.

## Testes e implementação de soluções

- Para Bash, execute `make bash-ci`; mantenha ShellCheck e shfmt sem erros e
  cubra comportamento com Bats.
- Para PowerShell, execute `make powershell-ci`; mantenha PSScriptAnalyzer sem
  erros e use Pester.
- Para conteúdo transversal, execute `make validate-repository` e
  `make repository-test`.
- Execute os comandos nos containers existentes. Não instale ferramentas
  globalmente nem adicione outro sistema de lint/build/test sem necessidade.
- Prefira mudanças pequenas e testes focados; não altere testes não relacionados
  para contornar falhas.

## Convenções de contribuição

- Siga `CONTRIBUTING.md` e use o template de Issue/Pull Request apropriado.
- Use mensagens de commit curtas e no imperativo, preferencialmente
  Conventional Commits (`docs:`, `feat:`, `fix:`, `test:`, `ci:`).
- Preserve independência de trilhas e equivalência didática; se não houver
  equivalente razoável na outra linguagem, explique o motivo.
- Não marque fases ou validações como concluídas até verificar os critérios.
