
from algoritmos.minimax import minimax


class AgenteMinimax:

    def __init__(self, profundidade=2):
        self.profundidade = profundidade

    def escolher_movimento(self, tabuleiro):

        _, movimento = minimax(
            tabuleiro.tabuleiro,
            self.profundidade
        )

        return movimento

