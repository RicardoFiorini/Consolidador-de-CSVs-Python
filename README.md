# Consolidador de CSVs com Python
*Uma ferramenta simples e poderosa para unir diversos arquivos CSV em um só lugar utilizando a biblioteca Pandas.*[1][2][3]
## Sobre o Projeto
Este script foi criado para resolver o problema de manipulação de dados fragmentados. Ele percorre automaticamente os arquivos de uma pasta e os agrupa em um único arquivo final, mantendo a integridade dos dados.
## Funcionalidades

- Leitura automatizada de múltiplos arquivos .csv.
- Unificação de dados através do Pandas (pd.concat).
- Geração de um arquivo de saída consolidado pronto para análise.
- Otimização de tempo em tarefas de Data Wrangling.
[3][4]
## Requisitos
Para rodar este projeto, você precisará ter o Python instalado e a biblioteca Pandas:
`pip install pandas`[1]
## Como Utilizar
```python

Clone o repositório e execute o script
python consolidar_pandas.py

```
> [!TIP]
> Para melhores resultados, certifique-se de que todos os arquivos CSV que você deseja consolidar possuam as mesmas colunas e cabeçalhos.
## Status de Desenvolvimento
| Recurso | Status |
| --- | --- |
| Consolidação básica | Concluído |
| Suporte a arquivos Excel | Em planejamento |
- [x] Implementar lógica de leitura com Pandas
- [x] Exportação para CSV único
- [ ] Interface gráfica simples (GUI)
