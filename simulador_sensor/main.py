import matplotlib.pyplot as plt
import sensor

def main():
    s = sensor.Sensor()
    s.gerar_dados()

    plt.plot(s.tempo, s.dados, label="Leitura do Sensor")
    plt.title("Simulador de Sensor")
    plt.xlabel("Tempo (s)")
    plt.ylabel("Temperatura (°C)")
    plt.grid(True)
    plt.legend()
    plt.show()

if __name__ == "__main__":
    main()
