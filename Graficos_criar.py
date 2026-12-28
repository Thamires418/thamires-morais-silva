# Importar as bibliotecas
import matplotlib.pyplot as plt
import seaborn as sns


# Criar a classe Graficos
class Graficos:

    def __init__(self, df):
        self.df = df.copy()

    # GRÁFICO 1: SITUAÇÃO DOS CLIENTES
    def grafico_status(self):

        dados = (
            self.df["Customer Status"]
            .value_counts()
            .sort_values()
        )

        fig, ax = plt.subplots(figsize=(9, 5))

        dados.plot(
            kind="barh",
            color="steelblue",
            ax=ax
        )

        ax.set_title("Situação dos clientes")
        ax.set_xlabel("Quantidade de clientes")
        ax.set_ylabel("Situação")

        fig.tight_layout()

        return fig

    # GRÁFICO 2: CATEGORIAS DE CANCELAMENTO
    def grafico_categorias(self):

        cancelados = self.df[
            self.df["Cancelou"] == 1
        ]

        dados = (
            cancelados["Churn Category"]
            .dropna()
            .value_counts()
            .sort_values()
        )

        if dados.empty:
            raise ValueError(
                "Não existem categorias de cancelamento disponíveis."
            )

        fig, ax = plt.subplots(figsize=(9, 5))

        dados.plot(
            kind="barh",
            color="indianred",
            ax=ax
        )

        ax.set_title("Categorias de cancelamento")
        ax.set_xlabel("Quantidade de cancelamentos")
        ax.set_ylabel("Categoria")

        fig.tight_layout()

        return fig

    # GRÁFICO 3: MOTIVOS DE CANCELAMENTO
    def grafico_motivos(self):

        cancelados = self.df[
            self.df["Cancelou"] == 1
        ]

        dados = (
            cancelados["Churn Reason"]
            .dropna()
            .value_counts()
            .head(10)
            .sort_values()
        )

        if dados.empty:
            raise ValueError(
                "Não existem motivos de cancelamento disponíveis."
            )

        fig, ax = plt.subplots(figsize=(10, 6))

        dados.plot(
            kind="barh",
            color="indianred",
            ax=ax
        )

        ax.set_title("10 principais motivos de cancelamento")
        ax.set_xlabel("Quantidade de cancelamentos")
        ax.set_ylabel("Motivo")

        fig.tight_layout()

        return fig

    # GRÁFICO 4: CHURN POR CONTRATO
    def grafico_contrato(self):

        dados = (
            self.df
            .groupby("Contract")["Cancelou"]
            .mean()
            .mul(100)
            .sort_values()
        )

        fig, ax = plt.subplots(figsize=(9, 5))

        dados.plot(
            kind="bar",
            color="steelblue",
            ax=ax
        )

        ax.set_title("Taxa de churn por contrato")
        ax.set_xlabel("Tipo de contrato")
        ax.set_ylabel("Taxa de churn (%)")
        ax.set_ylim(0, 100)
        ax.tick_params(axis="x", rotation=0)

        fig.tight_layout()

        return fig

    # GRÁFICO 5: CHURN POR SATISFAÇÃO
    def grafico_satisfacao(self):

        dados = (
            self.df
            .groupby("Satisfaction Score")["Cancelou"]
            .mean()
            .mul(100)
            .sort_index()
        )

        fig, ax = plt.subplots(figsize=(9, 5))

        dados.plot(
            kind="bar",
            color="darkorange",
            ax=ax
        )

        ax.set_title("Taxa de churn por satisfação")
        ax.set_xlabel("Pontuação de satisfação")
        ax.set_ylabel("Taxa de churn (%)")
        ax.set_ylim(0, 100)
        ax.tick_params(axis="x", rotation=0)

        fig.tight_layout()

        return fig

    # GRÁFICO 6: CHURN POR SERVIÇO DE INTERNET
    def grafico_internet(self):

        dados = (
            self.df
            .groupby("Internet Type")["Cancelou"]
            .mean()
            .mul(100)
            .sort_values()
        )

        fig, ax = plt.subplots(figsize=(9, 5))

        dados.plot(
            kind="bar",
            color="teal",
            ax=ax
        )

        ax.set_title("Taxa de churn por tipo de internet")
        ax.set_xlabel("Tipo de internet")
        ax.set_ylabel("Taxa de churn (%)")
        ax.set_ylim(0, 100)
        ax.tick_params(axis="x", rotation=20)

        fig.tight_layout()

        return fig

    # GRÁFICO 7: TEMPO DE PERMANÊNCIA
    def histograma_permanencia(self):

        fig, ax = plt.subplots(figsize=(9, 5))

        sns.histplot(
            data=self.df,
            x="Tenure in Months",
            bins=15,
            color="steelblue",
            ax=ax
        )

        ax.set_title("Tempo de permanência dos clientes")
        ax.set_xlabel("Tempo de permanência (meses)")
        ax.set_ylabel("Quantidade de clientes")

        fig.tight_layout()

        return fig

    # GRÁFICO 8: COBRANÇA MENSAL POR SITUAÇÃO
    def boxplot_cobranca(self):

        fig, ax = plt.subplots(figsize=(9, 5))

        sns.boxplot(
            data=self.df,
            x="Customer Status",
            y="Monthly Charge",
            color="steelblue",
            ax=ax
        )

        ax.set_title("Cobrança mensal por situação")
        ax.set_xlabel("Situação do cliente")
        ax.set_ylabel("Cobrança mensal")

        fig.tight_layout()

        return fig