import math
import matplotlib.pyplot as plt

# Constantes
GRAVIDADE = 9.81  # Aceleração da gravidade em m/s²

# Função para calcular a trajetória de um projétil
def simular_lancamento(velocidade_inicial, angulo_graus, coeficiente_ar, intervalo_tempo=0.01):
    """
    Simula o lançamento de um projétil dado a velocidade inicial e o ângulo de lançamento.
    
    Parâmetros:
    - velocidade_inicial: velocidade inicial em m/s
    - angulo_graus: ângulo de lançamento em graus
    - intervalo_tempo: intervalo de tempo para a simulação (em segundos)
    
    Retorna:
    - Listas com os valores de posição X e Y ao longo do tempo.
    """
    
    # Converte o ângulo para radianos
    angulo_rad = math.radians(angulo_graus)
    
    # Componentes da velocidade inicial
    velocidade_x = velocidade_inicial * math.cos(angulo_rad) # Vx = V * cos(θ)
    velocidade_y = velocidade_inicial * math.sin(angulo_rad) # Vy = V * sin(θ)

    # Listas para armazenar as posições
    posicoes_x = []
    posicoes_y = []

    # Variáveis de estado
    tempo = 0.0
    posicao_x = 0.0
    posicao_y = 0.0
    resistencia_ar_x = 0.0
    resistencia_ar_y = 0.0

    # Simulação
    while posicao_y >= 0:
        resistencia_ar_x = velocidade_x ** 2 * coeficiente_ar
        resistencia_ar_y = velocidade_y ** 2 * coeficiente_ar

        posicao_x = velocidade_x * tempo - 0.5 * resistencia_ar_x * tempo ** 2
        posicao_y = velocidade_y * tempo - 0.5 * (resistencia_ar_y + GRAVIDADE) * tempo ** 2

        if posicao_y < 0:
            break  # Não adiciona a posição negativa no final

        posicoes_x.append(posicao_x)
        posicoes_y.append(posicao_y)
        tempo += intervalo_tempo
    
    return posicoes_x, posicoes_y

# Função para plotar a trajetória
def plotar_trajetoria(posicoes_x, posicoes_y):
    plt.figure(figsize=(10, 5))
    plt.plot(posicoes_x, posicoes_y, label="Trajetória do Projétil")
    plt.xlabel("Distância X (m)")
    plt.ylabel("Altura Y (m)")
    plt.title("Simulação de Lançamento de Projétil")
    plt.legend()
    plt.grid(True)
    plt.show()

# Exemplo de uso
velocidade_inicial = 10  # m/s
angulo_graus = 45  # graus
coeficiente_arrasto = 0.47
densidade_ar = 1.225  # kg/m³
area = 0.1  # m²
massa = 10.0  # kg

coeficiente_ar = (0.5 * densidade_ar * area * coeficiente_arrasto) / massa

# Executa a simulação
posicoes_x, posicoes_y = simular_lancamento(velocidade_inicial, angulo_graus, coeficiente_ar)
# Plota o resultado
plotar_trajetoria(posicoes_x, posicoes_y)
