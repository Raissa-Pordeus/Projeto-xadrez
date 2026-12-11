
import chess
from avaliacao.funcao_avaliacao import avaliar_posicao


def minimax(tabuleiro, profundidade):

    # Caso tenha chegado ao limite da busca
    # ou a partida tenha terminado
    if profundidade == 0 or tabuleiro.is_game_over():
        return avaliar_posicao(tabuleiro), None

    melhor_movimento = None

    # MAX: jogador das brancas
    if tabuleiro.turn == chess.WHITE:

        melhor_valor = float('-inf')

        for movimento in tabuleiro.legal_moves:

            tabuleiro.push(movimento)

            valor, _ = minimax(tabuleiro, profundidade - 1)

            tabuleiro.pop()

            if valor > melhor_valor:
                melhor_valor = valor
                melhor_movimento = movimento

        return melhor_valor, melhor_movimento

    # MIN: jogador das pretas
    else:

        melhor_valor = float('inf')

        for movimento in tabuleiro.legal_moves:

            tabuleiro.push(movimento)

            valor, _ = minimax(tabuleiro, profundidade - 1)

            tabuleiro.pop()

            if valor < melhor_valor:
                melhor_valor = valor
                melhor_movimento = movimento

        return melhor_valor, melhor_movimento

