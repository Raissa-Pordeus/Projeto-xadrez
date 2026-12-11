
import random


class AgenteAleatorio:

    def escolher_movimento(self, tabuleiro):
        movimentos = tabuleiro.obter_movimentos_legais()

        if not movimentos:
            return None

        return random.choice(movimentos)

