import pandas as pd
import glob
import os

def consolidar_csv_pandas(diretorio_entrada, arquivo_saida):
    """
    Lê todos os arquivos CSV em um diretório, os combina e salva em
    um único arquivo mestre, usando pandas.

    Argumentos:
    diretorio_entrada (str): O caminho para o diretório contendo os CSVs.
    arquivo_saida (str): O nome do arquivo CSV mestre a ser criado.
    """
    
    # 1. Criar o padrão para encontrar os arquivos (ex: 'meus_csvs/*.csv')
    padrao_arquivos = os.path.join(diretorio_entrada, '*.csv')

    # 2. Usar glob para listar todos os arquivos que correspondem ao padrão
    lista_arquivos_csv = glob.glob(padrao_arquivos)
    
    if not lista_arquivos_csv:
        print(f"Nenhum arquivo .csv encontrado em '{diretorio_entrada}'.")
        return

    print(f"Arquivos encontrados: {len(lista_arquivos_csv)}")

    # 3. Ler e concatenar os arquivos
    # Criamos uma lista de DataFrames, um para cada arquivo
    lista_dataframes = []
    for arquivo in lista_arquivos_csv:
        try:
            df = pd.read_csv(arquivo)
            lista_dataframes.append(df)
        except pd.errors.EmptyDataError:
            print(f"Aviso: O arquivo '{arquivo}' está vazio e será ignorado.")
        except Exception as e:
            print(f"Erro ao ler '{arquivo}': {e}")

    if not lista_dataframes:
        print("Nenhum dado válido para consolidar.")
        return

    # 4. Combinar todos os DataFrames da lista em um único DataFrame
    # ignore_index=True reinicia o índice no arquivo mestre
    df_mestre = pd.concat(lista_dataframes, ignore_index=True)

    # 5. Salvar o DataFrame mestre em um novo arquivo CSV
    # index=False evita que o pandas adicione uma coluna de índice
    df_mestre.to_csv(arquivo_saida, index=False, encoding='utf-8')

    print(f"Sucesso! Arquivos consolidados em '{arquivo_saida}'.")
    print(f"Total de linhas no arquivo mestre: {len(df_mestre)}")