
import chess


class Tabuleiro:
    def __init__(self):
        self.tabuleiro = chess.Board()

    def exibir(self):
        print(self.tabuleiro)

    def obter_movimentos_legais(self):
        return list(self.tabuleiro.legal_moves)

    def realizar_movimento(self, movimento):
        movimento = chess.Move.from_uci(movimento)

        if movimento in self.tabuleiro.legal_moves:
            self.tabuleiro.push(movimento)
            return True

        return False

    def jogo_terminou(self):
        return self.tabuleiro.is_game_over()

