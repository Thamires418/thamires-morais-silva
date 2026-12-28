import pandas as pd

def carregar_arquivo(upload):

    if '.csv' in upload.name:
        df = pd.read_csv(upload)
    if '.xlsx' in upload.name:
        df = pd.read_excel(upload)

    return df

