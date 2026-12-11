
from tabuleiro import Tabuleiro
from agentes.agente_minimax import AgenteMinimax


def main():

    jogo = Tabuleiro()

    agente = AgenteMinimax(profundidade=2)

    print("TABULEIRO INICIAL:")
    jogo.exibir()

    movimento = agente.escolher_movimento(jogo)

    print("\nMOVIMENTO ESCOLHIDO PELO MIN-MAX:")
    print(movimento)

    if movimento:
        jogo.realizar_movimento(str(movimento))

    print("\nTABULEIRO APÓS A JOGADA:")
    jogo.exibir()


if __name__ == "__main__":
    main()

