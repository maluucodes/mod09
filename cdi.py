import os
import time
from random import random
from datetime import datetime
from sys import argv

import pandas as pd
import requests
import seaborn as sns

URL = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.4392/dados'


def pegar_taxa_cdi():
    try:
        response = requests.get(URL)
        response.raise_for_status()

    except requests.HTTPError as exc:
        print('Dado não encontrado.')
        print(exc)

    except Exception as exc:
        print('Erro ao buscar os dados.')
        print(exc)

    else:
        return response.json()[-1]['valor']


def criar_csv():
    taxa = pegar_taxa_cdi()

    if taxa is None:
        return

    for i in range(10):
        agora = datetime.now()
        data = agora.strftime('%Y/%m/%d')
        hora = agora.strftime('%H:%M:%S')

        valor_cdi = float(taxa) + (random() - 0.5)

        if not os.path.exists('taxa-cdi.csv'):
            with open('taxa-cdi.csv', 'w', encoding='utf8') as arquivo:
                arquivo.write('data,hora,taxa\n')

        with open('taxa-cdi.csv', 'a', encoding='utf8') as arquivo:
            arquivo.write(f'{data},{hora},{valor_cdi}\n')

        time.sleep(1)

    print('Arquivo criado com sucesso!')

def criar_grafico(nome_grafico):
    tabela = pd.read_csv('taxa-cdi.csv')

    grafico = sns.lineplot(
        x=tabela['hora'],
        y=tabela['taxa']
    )

    grafico.set_xticklabels(
        tabela['hora'],
        rotation=90
    )

    grafico.get_figure().savefig(f'{nome_grafico}.png')

    print('Gráfico criado com sucesso!')


def main():
    if len(argv) < 2:
        print('Informe o nome do gráfico.')
        return

    nome_grafico = argv[1]

    criar_csv()
    criar_grafico(nome_grafico)


if __name__ == '__main__':
    main()