Este projeto analisa o comportamento da inflação brasileira desde 2000 utilizando dados públicos do Banco Central.
O estudo inclui análise de picos inflacionários, tendências, médias móveis e classificação automática de regimes de inflação.

🔧 Desafios enfrentados

- Problema com excesso de arquivos gerados no ambiente virtual (venv)
  - Solução: uso correto de `.gitignore`
  - Resultado: repositório limpo e leve

- Erro ao salvar gráficos com matplotlib
  - Solução: criação automática da pasta `output/`
  - Resultado: pipeline de visualização funcionando corretamente