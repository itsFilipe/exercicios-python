import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

class Sensor:
    def __init__(
        self,
        leituras: int = 100,
        amplitude: float = 5.0,
        deslocamento: float = 20.0,
        ruido_std: float = 0.5,
        seed: int | None = 1,
    ):
        self.leituras = leituras
        self.amplitude = amplitude
        self.deslocamento = deslocamento
        self.ruido_std = ruido_std
        self.rng = np.random.default_rng(seed)
        self.tempo = np.zeros(leituras)
        self.sinal = np.zeros(leituras)
        self.dados = np.zeros(leituras)
        self.dados_limpos = np.zeros(leituras)
        self.falhas = np.zeros(leituras, dtype=bool)

    def gerar_dados(self):
        self.tempo = np.linspace(0, 10, self.leituras)
        self.sinal = self.deslocamento + self.amplitude * np.sin(self.tempo)
        ruido = self.rng.normal(0, self.ruido_std, size=self.leituras)
        self.dados = self.sinal + ruido
        self.dados_limpos = self.dados.copy()
        self.falhas = np.zeros(self.leituras, dtype=bool)

    def adicionar_falhas(self, quantidade: int = 3, intensidade: float = 15.0):
        indices = self.rng.choice(self.leituras, size=quantidade, replace=False)
        self.dados[indices] += intensidade
        self.dados_limpos = self.dados.copy()

    def limpar_falhas(self, janela: int = 5, limiar: float = 5.0):
        if janela < 3 or janela % 2 == 0:
            raise ValueError("janela must be an odd integer >= 3")
        if self.leituras < janela:
            raise ValueError(f"leituras ({self.leituras}) must be >= janela ({janela})")

        pad = janela // 2
        dados_pad = np.pad(self.dados, pad_width=pad, mode="reflect")
        janelas = sliding_window_view(dados_pad, window_shape=janela)
        mediana_local = np.median(janelas, axis=1)

        self.falhas = np.abs(self.dados - mediana_local) > limiar
        self.dados_limpos = self.dados.copy()

        if np.any(self.falhas) and not np.all(self.falhas):
            validos = ~self.falhas
            self.dados_limpos[self.falhas] = np.interp(
                self.tempo[self.falhas],
                self.tempo[validos],
                self.dados[validos],
            )

        return self.dados_limpos, self.falhas

    def salvar_csv(self, caminho: str = "dados_sensor.csv"):
        tabela = np.column_stack(
            (self.tempo, self.sinal, self.dados, self.dados_limpos, self.falhas.astype(int))
        )
        np.savetxt(
            caminho,
            tabela,
            delimiter=",",
            header="tempo,sinal,dados_brutos,dados_limpos,eh_falha",
            comments="",
            fmt=["%.4f", "%.4f", "%.4f", "%.4f", "%d"],
            encoding="utf-8",
        )
