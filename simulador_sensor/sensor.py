import numpy as np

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
        self.dados = np.zeros(leituras)

    def gerar_dados(self):
        self.tempo = np.linspace(0, 10, self.leituras)
        sinal = self.deslocamento + self.amplitude * np.sin(self.tempo)
        ruido = self.rng.normal(0, self.ruido_std, size=self.leituras)
        self.dados = sinal + ruido
