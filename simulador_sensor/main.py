import matplotlib.pyplot as plt
import sensor

def main():
    s = sensor.Sensor()
    s.gerar_dados()
    s.adicionar_falhas(quantidade=3, intensidade=15.0)
    s.limpar_falhas(janela=5, limiar=5.0)
    s.salvar_csv("dados_sensor.csv")

    limite = 24.0
    alerta_bruto = s.dados > limite
    alerta_limpo = s.dados_limpos > limite

    print(f"Falhas detectadas: {s.falhas.sum()}")
    print(f"Alertas antes da limpeza: {alerta_bruto.sum()}")
    print(f"Alertas depois da limpeza: {alerta_limpo.sum()}")
    print("Dados salvos em: dados_sensor.csv")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 7), sharex=True)

    # Before cleaning
    ax1.plot(s.tempo, s.sinal, linestyle="--", color="gray", label="Sinal Perfeito")
    ax1.plot(s.tempo, s.dados, label="Leitura Bruta")
    ax1.axhline(limite, color="red", linestyle="--", label=f"Limite ({limite} °C)")
    ax1.scatter(s.tempo[alerta_bruto], s.dados[alerta_bruto], color="red", zorder=4, label="Alerta")
    ax1.scatter(
        s.tempo[s.falhas],
        s.dados[s.falhas],
        color="black",
        marker="x",
        s=80,
        zorder=5,
        label="Falha Detectada",
    )
    ax1.set_title("Antes da limpeza (com falhas)")
    ax1.set_ylabel("Temperatura (°C)")
    ax1.grid(True)
    ax1.legend()

    # After cleaning
    ax2.plot(s.tempo, s.sinal, linestyle="--", color="gray", label="Sinal Perfeito")
    ax2.plot(s.tempo, s.dados_limpos, color="green", label="Leitura Limpa")
    ax2.axhline(limite, color="red", linestyle="--", label=f"Limite ({limite} °C)")
    ax2.scatter(
        s.tempo[alerta_limpo],
        s.dados_limpos[alerta_limpo],
        color="red",
        zorder=4,
        label="Alerta Real",
    )
    ax2.set_title("Depois da limpeza (picos interpolados)")
    ax2.set_xlabel("Tempo (s)")
    ax2.set_ylabel("Temperatura (°C)")
    ax2.grid(True)
    ax2.legend()

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
