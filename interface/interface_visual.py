
import tkinter as tk
from tkinter import ttk, messagebox
import chess
import threading
import queue

from agentes.agente_minimax import AgenteMinimax
from tabuleiro import Tabuleiro


class InterfaceXadrez:

    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Xadrez | MIN-MAX")
        self.janela.geometry("720x790")
        self.janela.resizable(False, False)
        self.janela.configure(bg="#F7F7F5")

        self.tabuleiro = chess.Board()
        self.agente = AgenteMinimax(profundidade=2)

        self.casa_selecionada = None
        self.botoes = {}
        self.pensando = False
        self.fila_resultado = queue.Queue()

        self.cor_clara = "#F0EDE5"
        self.cor_escura = "#B5A18A"
        self.cor_selecionada = "#A9C98A"
        self.cor_ultimo_movimento = "#E8D98C"
        self.cor_xeque = "#D98282"

        self.criar_interface()
        self.atualizar_tabuleiro()

    def criar_interface(self):

        # Título
        titulo = tk.Label(
            self.janela,
            text="XADREZ",
            font=("Arial", 25, "bold"),
            fg="#333333",
            bg="#F7F7F5"
        )
        titulo.pack(pady=(20, 5))

        subtitulo = tk.Label(
            self.janela,
            text="Humano vs MIN-MAX",
            font=("Arial", 11),
            fg="#777777",
            bg="#F7F7F5"
        )
        subtitulo.pack(pady=(0, 15))

        # Configurações
        configuracoes = tk.Frame(
            self.janela,
            bg="#F7F7F5"
        )
        configuracoes.pack(pady=10)

        tk.Label(
            configuracoes,
            text="Dificuldade:",
            font=("Arial", 11),
            bg="#F7F7F5",
            fg="#444444"
        ).pack(side=tk.LEFT, padx=5)

        self.dificuldade = tk.StringVar(value="2")

        self.seletor_dificuldade = ttk.Combobox(
            configuracoes,
            textvariable=self.dificuldade,
            values=["1", "2", "3"],
            state="readonly",
            width=5,
            font=("Arial", 11)
        )
        self.seletor_dificuldade.pack(side=tk.LEFT, padx=5)

        # Tabuleiro
        self.tabuleiro_frame = tk.Frame(
            self.janela,
            bg="#F7F7F5"
        )
        self.tabuleiro_frame.pack(pady=10)

        for linha in range(8):
            for coluna in range(8):

                cor = (
                    self.cor_clara
                    if (linha + coluna) % 2 == 0
                    else self.cor_escura
                )

                casa = chess.square(coluna, 7 - linha)

                botao = tk.Button(
                    self.tabuleiro_frame,
                    text="",
                    font=("DejaVu Sans", 29),
                    width=2,
                    height=1,
                    bg=cor,
                    activebackground=cor,
                    relief="flat",
                    borderwidth=0,
                    command=lambda c=casa: self.clicar_casa(c)
                )

                botao.grid(
                    row=linha,
                    column=coluna,
                    ipadx=11,
                    ipady=10
                )

                self.botoes[casa] = botao

        # Status da partida
        self.status = tk.Label(
            self.janela,
            text="Sua vez — Jogador branco",
            font=("Arial", 12, "bold"),
            fg="#444444",
            bg="#F7F7F5"
        )
        self.status.pack(pady=12)

        # Botão de nova partida
        self.botao_nova_partida = tk.Button(
            self.janela,
            text="Nova partida",
            font=("Arial", 11, "bold"),
            bg="#444444",
            fg="white",
            activebackground="#666666",
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=10,
            command=self.nova_partida
        )
        self.botao_nova_partida.pack(pady=10)

        # Informações
        informacao = tk.Label(
            self.janela,
            text="Você joga com as peças brancas.",
            font=("Arial", 9),
            fg="#888888",
            bg="#F7F7F5"
        )
        informacao.pack(pady=5)

    def atualizar_tabuleiro(self):

        for casa, botao in self.botoes.items():

            linha = 7 - chess.square_rank(casa)
            coluna = chess.square_file(casa)

            cor = (
                self.cor_clara
                if (linha + coluna) % 2 == 0
                else self.cor_escura
            )

            peca = self.tabuleiro.piece_at(casa)

            simbolo = (
                peca.unicode_symbol()
                if peca is not None
                else ""
            )

            # Destaca o último movimento
            if self.tabuleiro.move_stack:
                ultimo_movimento = self.tabuleiro.peek()

                if casa in (
                    ultimo_movimento.from_square,
                    ultimo_movimento.to_square
                ):
                    cor = self.cor_ultimo_movimento

            # Destaca a peça selecionada
            if casa == self.casa_selecionada:
                cor = self.cor_selecionada

            # Destaca o rei em xeque
            if (
                peca is not None
                and peca.piece_type == chess.KING
                and self.tabuleiro.is_check()
                and peca.color == self.tabuleiro.turn
            ):
                cor = self.cor_xeque

            botao.config(
                text=simbolo,
                bg=cor,
                activebackground=cor
            )

    def clicar_casa(self, casa):

        if self.pensando:
            return

        if self.tabuleiro.is_game_over():
            return

        if self.tabuleiro.turn != chess.WHITE:
            return

        peca = self.tabuleiro.piece_at(casa)

        # Seleciona uma peça branca
        if self.casa_selecionada is None:

            if peca is not None and peca.color == chess.WHITE:
                self.casa_selecionada = casa
                self.atualizar_tabuleiro()

            return

        # Desmarca a peça selecionada
        if casa == self.casa_selecionada:
            self.casa_selecionada = None
            self.atualizar_tabuleiro()
            return

        # Cria o movimento
        movimento = chess.Move(
            self.casa_selecionada,
            casa
        )

        peca_selecionada = self.tabuleiro.piece_at(
            self.casa_selecionada
        )

        # Promoção automática para dama
        if (
            peca_selecionada.piece_type == chess.PAWN
            and chess.square_rank(casa) == 7
        ):
            movimento = chess.Move(
                self.casa_selecionada,
                casa,
                promotion=chess.QUEEN
            )

        # Verifica se o movimento é legal
        if movimento in self.tabuleiro.legal_moves:

            self.tabuleiro.push(movimento)
            self.casa_selecionada = None

            self.atualizar_tabuleiro()

            if self.tabuleiro.is_game_over():
                self.verificar_fim_de_jogo()
                return

            self.status.config(
                text="MIN-MAX está pensando..."
            )

            self.pensando = True
            self.seletor_dificuldade.config(state="disabled")
            self.botao_nova_partida.config(state="disabled")

            self.janela.after(
                200,
                self.jogar_minimax
            )

        else:

            # Permite selecionar outra peça branca
            if peca is not None and peca.color == chess.WHITE:
                self.casa_selecionada = casa
            else:
                self.casa_selecionada = None

            self.atualizar_tabuleiro()

    def jogar_minimax(self):

        profundidade = int(self.dificuldade.get())

        # Prepara o tabuleiro para o agente existente
        tabuleiro_atual = Tabuleiro()
        tabuleiro_atual.tabuleiro = self.tabuleiro.copy()

        self.agente = AgenteMinimax(
            profundidade=profundidade
        )

        # Calcula a jogada em segundo plano
        def calcular_movimento():

            try:
                movimento = self.agente.escolher_movimento(
                    tabuleiro_atual
                )

                self.fila_resultado.put(
                    (movimento, None)
                )

            except Exception as erro:
                self.fila_resultado.put(
                    (None, erro)
                )

        threading.Thread(
            target=calcular_movimento,
            daemon=True
        ).start()

        self.verificar_resposta_minimax()

    def verificar_resposta_minimax(self):

        try:
            movimento, erro = self.fila_resultado.get_nowait()

        except queue.Empty:

            self.janela.after(
                100,
                self.verificar_resposta_minimax
            )
            return

        self.pensando = False
        self.seletor_dificuldade.config(state="readonly")
        self.botao_nova_partida.config(state="normal")

        if erro is not None:
            messagebox.showerror(
                "Erro",
                f"Não foi possível calcular a jogada:\n{erro}"
            )
            self.status.config(text="Ocorreu um erro na jogada.")
            return

        if movimento is not None:
            self.tabuleiro.push(movimento)

        self.atualizar_tabuleiro()

        if self.tabuleiro.is_game_over():
            self.verificar_fim_de_jogo()

        else:
            if self.tabuleiro.is_check():
                self.status.config(
                    text="Xeque! Sua vez — Jogador branco"
                )
            else:
                self.status.config(
                    text="Sua vez — Jogador branco"
                )

    def verificar_fim_de_jogo(self):

        if self.tabuleiro.is_checkmate():

            if self.tabuleiro.turn == chess.WHITE:
                mensagem = "Xeque-mate! O MIN-MAX venceu."
            else:
                mensagem = "Xeque-mate! Você venceu."

            titulo = "Fim de jogo"

        elif self.tabuleiro.is_stalemate():
            mensagem = "A partida terminou empatada por afogamento!"
            titulo = "Empate"

        elif self.tabuleiro.is_insufficient_material():
            mensagem = "Empate por material insuficiente!"
            titulo = "Empate"

        elif self.tabuleiro.is_seventyfive_moves():
            mensagem = "Empate pela regra dos 75 movimentos!"
            titulo = "Empate"

        elif self.tabuleiro.is_fivefold_repetition():
            mensagem = "Empate por repetição de posição!"
            titulo = "Empate"

        else:
            mensagem = "A partida terminou empatada!"
            titulo = "Empate"

        self.status.config(text=mensagem)

        messagebox.showinfo(
            titulo,
            mensagem
        )

    def nova_partida(self):

        if self.pensando:
            return

        self.tabuleiro.reset()
        self.casa_selecionada = None

        self.status.config(
            text="Sua vez — Jogador branco"
        )

        self.atualizar_tabuleiro()

    def executar(self):
        self.janela.mainloop()


if __name__ == "__main__":
    interface = InterfaceXadrez()
    interface.executar()

