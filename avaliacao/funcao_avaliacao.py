
import chess

VALORES_PEÇAS = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

CASAS_CENTRAIS = [
    chess.D4,
    chess.E4,
    chess.D5,
    chess.E5
]

def avaliar_material(tabuleiro):
    pontuacao = 0

    for tipo_peca, valor in VALORES_PEÇAS.items():
        pontuacao += len(tabuleiro.pieces(tipo_peca, chess.WHITE)) * valor
        pontuacao -= len(tabuleiro.pieces(tipo_peca, chess.BLACK)) * valor

    return pontuacao


def avaliar_centro(tabuleiro):
    pontuacao = 0

    for casa in CASAS_CENTRAIS:
        if tabuleiro.is_attacked_by(chess.WHITE, casa):
            pontuacao += 0.2

        if tabuleiro.is_attacked_by(chess.BLACK, casa):
            pontuacao -= 0.2

    return pontuacao


def avaliar_desenvolvimento(tabuleiro):
    pontuacao = 0

    casas_iniciais_brancas = [
        chess.B1, chess.G1, chess.C1, chess.F1
    ]

    casas_iniciais_pretas = [
        chess.B8, chess.G8, chess.C8, chess.F8
    ]

    for casa in casas_iniciais_brancas:
        peca = tabuleiro.piece_at(casa)
        if peca is None:
            pontuacao += 0.2

    for casa in casas_iniciais_pretas:
        peca = tabuleiro.piece_at(casa)
        if peca is None:
            pontuacao -= 0.2

    return pontuacao


def avaliar_mobilidade(tabuleiro):
    copia = tabuleiro.copy()

    copia.turn = chess.WHITE
    movimentos_brancos = len(list(copia.legal_moves))

    copia.turn = chess.BLACK
    movimentos_pretos = len(list(copia.legal_moves))

    return (movimentos_brancos - movimentos_pretos) * 0.05


def avaliar_posicao(tabuleiro):
    if tabuleiro.is_checkmate():
        if tabuleiro.turn == chess.WHITE:
            return -10000
        return 10000

    if tabuleiro.is_game_over():
        return 0

    pontuacao = 0

    pontuacao += avaliar_material(tabuleiro)
    pontuacao += avaliar_centro(tabuleiro)
    pontuacao += avaliar_desenvolvimento(tabuleiro)
    pontuacao += avaliar_mobilidade(tabuleiro)

    return pontuacao

