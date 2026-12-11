
import chess
import time

from tabuleiro import Tabuleiro
from agentes.agente_aleatorio import AgenteAleatorio
from agentes.agente_minimax import AgenteMinimax


def executar_partida(profundidade, minimax_brancas):
    jogo = Tabuleiro()

    agente_minimax = AgenteMinimax(profundidade=profundidade)
    agente_aleatorio = AgenteAleatorio()

    tempo_total = 0
    quantidade_decisoes = 0

    while not jogo.jogo_terminou():

        if jogo.tabuleiro.turn == chess.WHITE:
            agente = agente_minimax if minimax_brancas else agente_aleatorio
            turno_minimax = minimax_brancas
        else:
            agente = agente_aleatorio if minimax_brancas else agente_minimax
            turno_minimax = not minimax_brancas

        inicio = time.perf_counter()

        movimento = agente.escolher_movimento(jogo)

        fim = time.perf_counter()

        if turno_minimax:
            tempo_total += fim - inicio
            quantidade_decisoes += 1

        if movimento is None:
            break

        jogo.realizar_movimento(str(movimento))

    resultado = jogo.tabuleiro.result()

    if resultado == "1-0":
        vencedor = "MIN-MAX" if minimax_brancas else "ALEATORIO"
    elif resultado == "0-1":
        vencedor = "ALEATORIO" if minimax_brancas else "MIN-MAX"
    else:
        vencedor = "EMPATE"

    return vencedor, tempo_total, quantidade_decisoes


def executar_simulacoes():
    profundidades = [1, 2, 3]
    partidas_por_profundidade = 10

    print("COMPARAÇÃO DE PROFUNDIDADES DO MIN-MAX")
    print("=" * 50)

    for profundidade in profundidades:

        vitorias = 0
        derrotas = 0
        empates = 0

        tempo_total = 0
        quantidade_decisoes = 0

        print(f"\nMIN-MAX - PROFUNDIDADE {profundidade}")
        print("-" * 50)

        for partida in range(partidas_por_profundidade):

            minimax_brancas = partida % 2 == 0

            vencedor, tempo, decisoes = executar_partida(
                profundidade,
                minimax_brancas
            )

            tempo_total += tempo
            quantidade_decisoes += decisoes

            if vencedor == "MIN-MAX":
                vitorias += 1
            elif vencedor == "ALEATORIO":
                derrotas += 1
            else:
                empates += 1

            cor = "brancas" if minimax_brancas else "pretas"

            print(
                f"Partida {partida + 1}: "
                f"MIN-MAX nas {cor} | {vencedor}"
            )

        taxa_vitoria = (vitorias / partidas_por_profundidade) * 100

        tempo_medio = (
            tempo_total / quantidade_decisoes
            if quantidade_decisoes > 0 else 0
        )

        print("\nRESULTADOS:")
        print(f"Vitórias: {vitorias}")
        print(f"Derrotas: {derrotas}")
        print(f"Empates: {empates}")
        print(f"Taxa de vitória: {taxa_vitoria:.1f}%")
        print(f"Tempo total de decisão: {tempo_total:.2f} segundos")
        print(f"Tempo médio por decisão: {tempo_medio:.4f} segundos")


if __name__ == "__main__":
    executar_simulacoes()

