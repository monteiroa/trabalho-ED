
import tkinter as tk
from tkinter import ttk, messagebox

from src.importacao import carregar_dados
from src.consultas import (
    buscar_por_texto,
    filtrar_por_categoria,
    filtrar_por_intervalo,
    obter_top_n,
)
from src.estatisticas import gerar_resumo_estatistico
from src.relatorio import gerar_relatorio


class InterfaceTurismo:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Turismo Data | Análise de Dados")
        self.janela.geometry("1250x780")
        self.janela.minsize(1000, 650)
        self.janela.configure(bg="#101916")

        self.dados = []
        self.resumo = {}
        self.resultados = []

        self._configurar_estilo()
        self._montar_interface()
        self.carregar_base()

    def _configurar_estilo(self):
        estilo = ttk.Style()
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            background="#17231f",
            foreground="#e8f0ec",
            fieldbackground="#17231f",
            rowheight=30,
            borderwidth=0,
            font=("Segoe UI", 9),
        )

        estilo.configure(
            "Treeview.Heading",
            background="#24372f",
            foreground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padding=9,
        )

        estilo.map(
            "Treeview",
            background=[("selected", "#287653")],
            foreground=[("selected", "#ffffff")],
        )

        estilo.configure(
            "TCombobox",
            fieldbackground="#17231f",
            background="#24372f",
            foreground="#ffffff",
            arrowcolor="#ffffff",
            padding=6,
        )

        estilo.configure(
            "TNotebook",
            background="#101916",
            borderwidth=0,
        )

        estilo.configure(
            "TNotebook.Tab",
            background="#1b2923",
            foreground="#dce8e1",
            padding=(18, 10),
            font=("Segoe UI", 9, "bold"),
        )

        estilo.map(
            "TNotebook.Tab",
            background=[("selected", "#287653")],
            foreground=[("selected", "#ffffff")],
        )

    def _montar_interface(self):
        topo = tk.Frame(self.janela, bg="#14251d", height=92)
        topo.pack(fill="x")
        topo.pack_propagate(False)

        bloco_titulo = tk.Frame(topo, bg="#14251d")
        bloco_titulo.pack(side="left", padx=28, pady=17)

        tk.Label(
            bloco_titulo,
            text="TURISMO DATA",
            bg="#14251d",
            fg="#ffffff",
            font=("Segoe UI", 20, "bold"),
        ).pack(anchor="w")

        tk.Label(
            bloco_titulo,
            text="Painel de análise de chegadas internacionais ao Brasil",
            bg="#14251d",
            fg="#a9c1b3",
            font=("Segoe UI", 9),
        ).pack(anchor="w", pady=(2, 0))

        self.botao_atualizar = tk.Button(
            topo,
            text="↻  Atualizar dados",
            command=self.carregar_base,
            bg="#287653",
            fg="white",
            activebackground="#338c63",
            activeforeground="white",
            relief="flat",
            padx=16,
            pady=10,
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
        )
        self.botao_atualizar.pack(side="right", padx=28, pady=25)

        corpo = tk.Frame(self.janela, bg="#101916")
        corpo.pack(fill="both", expand=True, padx=24, pady=20)

        self.abas = ttk.Notebook(corpo)
        self.abas.pack(fill="both", expand=True)

        self.aba_painel = tk.Frame(self.abas, bg="#101916")
        self.aba_consultas = tk.Frame(self.abas, bg="#101916")
        self.aba_analises = tk.Frame(self.abas, bg="#101916")

        self.abas.add(self.aba_painel, text="  VISÃO GERAL  ")
        self.abas.add(self.aba_consultas, text="  CONSULTAS  ")
        self.abas.add(self.aba_analises, text="  ANÁLISES E RELATÓRIOS  ")

        self._montar_painel()
        self._montar_consultas()
        self._montar_analises()

        self.status = tk.Label(
            self.janela,
            text="Aguardando carregamento dos dados...",
            bg="#0b120f",
            fg="#9fb5a8",
            anchor="w",
            padx=24,
            pady=9,
            font=("Segoe UI", 8),
        )
        self.status.pack(fill="x", side="bottom")

    def _titulo_secao(self, pai, titulo, subtitulo=None):
        tk.Label(
            pai,
            text=titulo,
            bg="#101916",
            fg="#ffffff",
            font=("Segoe UI", 15, "bold"),
        ).pack(anchor="w")

        if subtitulo:
            tk.Label(
                pai,
                text=subtitulo,
                bg="#101916",
                fg="#91a99a",
                font=("Segoe UI", 9),
            ).pack(anchor="w", pady=(3, 12))

    def _cartao(self, pai, titulo, variavel, cor="#287653"):
        quadro = tk.Frame(
            pai,
            bg="#1a2922",
            highlightthickness=1,
            highlightbackground="#2a4035"
        )
        quadro.pack(side="left", fill="both", expand=True, padx=(0, 12))

        tk.Frame(quadro, bg=cor, height=4).pack(fill="x")

        tk.Label(
            quadro,
            text=titulo.upper(),
            bg="#1a2922",
            fg="#9fb5a8",
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=16, pady=(13, 4))

        tk.Label(
            quadro,
            textvariable=variavel,
            bg="#1a2922",
            fg="#ffffff",
            font=("Segoe UI", 19, "bold")
        ).pack(anchor="w", padx=16, pady=(0, 14))

    def _montar_painel(self):
        area = tk.Frame(self.aba_painel, bg="#101916")
        area.pack(fill="both", expand=True, padx=18, pady=18)

        self._titulo_secao(
            area,
            "Resumo do turismo",
            "Indicadores calculados a partir dos registros importados.",
        )

        cards = tk.Frame(area, bg="#101916")
        cards.pack(fill="x", pady=(4, 22))

        self.var_registros = tk.StringVar(value="—")
        self.var_chegadas = tk.StringVar(value="—")
        self.var_media = tk.StringVar(value="—")
        self.var_pico = tk.StringVar(value="—")

        self._cartao(cards, "Registros analisados", self.var_registros)
        self._cartao(cards, "Total de chegadas", self.var_chegadas, "#3b9b78")
        self._cartao(cards, "Média por registro", self.var_media, "#b58b45")
        self._cartao(cards, "Maior registro", self.var_pico, "#5689a5")

        baixo = tk.Frame(area, bg="#101916")
        baixo.pack(fill="both", expand=True)

        esquerda = tk.Frame(
            baixo,
            bg="#1a2922",
            padx=18,
            pady=16
        )
        esquerda.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        direita = tk.Frame(
            baixo,
            bg="#1a2922",
            padx=18,
            pady=16
        )
        direita.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        tk.Label(
            esquerda,
            text="PRINCIPAIS DESTAQUES",
            bg="#1a2922",
            fg="#ffffff",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 12))

        self.lista_destaques = tk.Listbox(
            esquerda,
            bg="#1a2922",
            fg="#dce8e1",
            selectbackground="#287653",
            relief="flat",
            font=("Segoe UI", 9),
            height=9,
            highlightthickness=0,
            activestyle="none"
        )
        self.lista_destaques.pack(fill="both", expand=True)

        tk.Label(
            direita,
            text="TOP 5 PAÍSES POR CHEGADAS",
            bg="#1a2922",
            fg="#ffffff",
            font=("Segoe UI", 10, "bold")
        ).pack(anchor="w", pady=(0, 12))

        self.lista_top = tk.Listbox(
            direita,
            bg="#1a2922",
            fg="#dce8e1",
            selectbackground="#287653",
            relief="flat",
            font=("Segoe UI", 9),
            height=9,
            highlightthickness=0,
            activestyle="none"
        )
        self.lista_top.pack(fill="both", expand=True)

    def _montar_consultas(self):
        area = tk.Frame(self.aba_consultas, bg="#101916")
        area.pack(fill="both", expand=True, padx=18, pady=18)

        self._titulo_secao(
            area,
            "Consultar registros",
            "Combine os filtros ou pesquise parte do nome de um país.",
        )

        filtros = tk.Frame(
            area,
            bg="#1a2922",
            padx=14,
            pady=14
        )
        filtros.pack(fill="x", pady=(0, 14))

        self.var_busca = tk.StringVar()
        self.var_uf = tk.StringVar(value="Todas")
        self.var_via = tk.StringVar(value="Todas")
        self.var_min = tk.StringVar()
        self.var_max = tk.StringVar()

        self._campo_texto(filtros, "País (texto)", self.var_busca, 0, 0, 25)
        self._campo_combo(filtros, "UF", self.var_uf, ["Todas"], 0, 1, 20)
        self._campo_combo(filtros, "Via de acesso", self.var_via, ["Todas"], 0, 2, 20)
        self._campo_texto(filtros, "Chegadas mínimas", self.var_min, 1, 0, 15)
        self._campo_texto(filtros, "Chegadas máximas", self.var_max, 1, 1, 15)

        botoes = tk.Frame(filtros, bg="#1a2922")
        botoes.grid(row=1, column=2, sticky="w", padx=8, pady=(14, 2))

        tk.Button(
            botoes,
            text="Aplicar filtros",
            command=self.aplicar_filtros,
            bg="#287653",
            fg="white",
            activebackground="#338c63",
            relief="flat",
            padx=14,
            pady=8,
            cursor="hand2",
            font=("Segoe UI", 9, "bold")
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            botoes,
            text="Limpar",
            command=self.limpar_filtros,
            bg="#34463d",
            fg="white",
            activebackground="#42594d",
            relief="flat",
            padx=14,
            pady=8,
            cursor="hand2",
            font=("Segoe UI", 9, "bold")
        ).pack(side="left")

        faixa = tk.Frame(area, bg="#101916")
        faixa.pack(fill="x", pady=(0, 8))

        self.label_resultados = tk.Label(
            faixa,
            text="Nenhuma consulta realizada.",
            bg="#101916",
            fg="#c6d6cc",
            font=("Segoe UI", 9, "bold")
        )
        self.label_resultados.pack(side="left")

        tk.Button(
            faixa,
            text="Mostrar maiores chegadas",
            command=self.mostrar_top,
            bg="#24372f",
            fg="#ffffff",
            activebackground="#344b40",
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
            font=("Segoe UI", 8, "bold")
        ).pack(side="right")

        tabela_area = tk.Frame(area, bg="#17231f")
        tabela_area.pack(fill="both", expand=True)

        colunas = ("pais", "uf", "via", "mes", "ano", "chegadas")

        self.tabela = ttk.Treeview(
            tabela_area,
            columns=colunas,
            show="headings"
        )

        titulos = {
            "pais": "País de origem",
            "uf": "UF",
            "via": "Via de acesso",
            "mes": "Mês",
            "ano": "Ano",
            "chegadas": "Chegadas",
        }

        larguras = {
            "pais": 230,
            "uf": 170,
            "via": 140,
            "mes": 120,
            "ano": 80,
            "chegadas": 120
        }

        for coluna in colunas:
            self.tabela.heading(coluna, text=titulos[coluna])
            self.tabela.column(
                coluna,
                width=larguras[coluna],
                anchor="w"
            )

        barra_y = ttk.Scrollbar(
            tabela_area,
            orient="vertical",
            command=self.tabela.yview
        )

        barra_x = ttk.Scrollbar(
            tabela_area,
            orient="horizontal",
            command=self.tabela.xview
        )

        self.tabela.configure(
            yscrollcommand=barra_y.set,
            xscrollcommand=barra_x.set
        )

        self.tabela.grid(row=0, column=0, sticky="nsew")
        barra_y.grid(row=0, column=1, sticky="ns")
        barra_x.grid(row=1, column=0, sticky="ew")

        tabela_area.rowconfigure(0, weight=1)
        tabela_area.columnconfigure(0, weight=1)

    def _campo_texto(self, pai, titulo, variavel, linha, coluna, largura):
        quadro = tk.Frame(pai, bg="#1a2922")
        quadro.grid(
            row=linha,
            column=coluna,
            sticky="w",
            padx=8,
            pady=5
        )

        tk.Label(
            quadro,
            text=titulo,
            bg="#1a2922",
            fg="#a9c1b3",
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", pady=(0, 5))

        tk.Entry(
            quadro,
            textvariable=variavel,
            width=largura,
            bg="#101916",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat",
            font=("Segoe UI", 9)
        ).pack(ipady=7)

    def _campo_combo(self, pai, titulo, variavel, valores, linha, coluna, largura):
        quadro = tk.Frame(pai, bg="#1a2922")
        quadro.grid(
            row=linha,
            column=coluna,
            sticky="w",
            padx=8,
            pady=5
        )

        tk.Label(
            quadro,
            text=titulo,
            bg="#1a2922",
            fg="#a9c1b3",
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", pady=(0, 5))

        combo = ttk.Combobox(
            quadro,
            textvariable=variavel,
            values=valores,
            width=largura,
            state="readonly"
        )
        combo.pack(ipady=3)

    def _montar_analises(self):
        area = tk.Frame(self.aba_analises, bg="#101916")
        area.pack(fill="both", expand=True, padx=18, pady=18)

        self._titulo_secao(
            area,
            "Análises e relatórios",
            "Consulte os indicadores produzidos pelo módulo de estatísticas.",
        )

        botoes = tk.Frame(area, bg="#101916")
        botoes.pack(fill="x", pady=(0, 14))

        tk.Button(
            botoes,
            text="Gerar relatório TXT",
            command=self.gerar_relatorio,
            bg="#287653",
            fg="white",
            activebackground="#338c63",
            relief="flat",
            padx=16,
            pady=10,
            cursor="hand2",
            font=("Segoe UI", 9, "bold")
        ).pack(side="left")

        conteudo = tk.Frame(
            area,
            bg="#1a2922",
            padx=18,
            pady=16
        )
        conteudo.pack(fill="both", expand=True)

        self.texto_analise = tk.Text(
            conteudo,
            wrap="word",
            bg="#1a2922",
            fg="#dce8e1",
            insertbackground="white",
            relief="flat",
            font=("Segoe UI", 10),
            padx=8,
            pady=8
        )
        self.texto_analise.pack(
            side="left",
            fill="both",
            expand=True
        )

        barra = ttk.Scrollbar(
            conteudo,
            orient="vertical",
            command=self.texto_analise.yview
        )
        barra.pack(side="right", fill="y")

        self.texto_analise.configure(yscrollcommand=barra.set)
        self.texto_analise.configure(state="disabled")

    def carregar_base(self):
        try:
            self.dados = carregar_dados()

            if not self.dados:
                messagebox.showwarning(
                    "Sem dados",
                    "Nenhum registro foi carregado. Verifique o arquivo CSV em dados/original."
                )
                self.status.config(text="Nenhum registro encontrado na base.")
                return

            self.resumo = gerar_resumo_estatistico(self.dados)
            self.resultados = self.dados[:]

            self._atualizar_indicadores()
            self._atualizar_opcoes()
            self._preencher_tabela(self.resultados)
            self._atualizar_analises()

            self.status.config(
                text=f"Base carregada: {len(self.dados):,} registros disponíveis.".replace(",", ".")
            )

        except FileNotFoundError:
            messagebox.showerror(
                "Arquivo não encontrado",
                "Não foi possível localizar dados/original/chegadas_2025.csv."
            )
            self.status.config(text="Falha ao localizar o arquivo CSV.")

        except Exception as erro:
            messagebox.showerror("Erro ao carregar", str(erro))
            self.status.config(text="Ocorreu um erro durante a importação.")

    def _atualizar_indicadores(self):
        gerais = self.resumo["gerais"]

        self.var_registros.set(
            f'{gerais["total_registros"]:,}'.replace(",", ".")
        )

        self.var_chegadas.set(
            f'{gerais["soma_chegadas"]:,}'.replace(",", ".")
        )

        self.var_media.set(
            f'{gerais["media_chegadas"]:,.2f}'
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )

        self.var_pico.set(
            f'{gerais["max_chegadas"]:,}'.replace(",", ".")
        )

        self.lista_destaques.delete(0, "end")

        for insight in self.resumo["insights"]:
            self.lista_destaques.insert("end", "• " + insight)

        self.lista_top.delete(0, "end")

        for posicao, (pais, info) in enumerate(
            self.resumo["top_10_paises_maiores"][:5],
            start=1
        ):
            total = f'{info["chegadas"]:,}'.replace(",", ".")
            self.lista_top.insert(
                "end",
                f"{posicao}. {pais} — {total} chegadas"
            )

    def _atualizar_opcoes(self):
        ufs = sorted({str(reg["UF"]) for reg in self.dados})
        vias = sorted({str(reg["Via_de_acesso"]) for reg in self.dados})

        self.var_uf.set("Todas")
        self.var_via.set("Todas")

        self._definir_combo(
            self.aba_consultas,
            "UF",
            ["Todas"] + ufs
        )

        self._definir_combo(
            self.aba_consultas,
            "Via de acesso",
            ["Todas"] + vias
        )

    def _definir_combo(self, pai, titulo, valores):
        def procurar(widget):
            for filho in widget.winfo_children():
                if isinstance(filho, ttk.Combobox):
                    quadro = filho.master

                    rotulos = [
                        item for item in quadro.winfo_children()
                        if isinstance(item, tk.Label)
                    ]

                    if rotulos and rotulos[0].cget("text") == titulo:
                        filho.configure(values=valores)
                        return True

                if procurar(filho):
                    return True

            return False

        procurar(pai)

    def aplicar_filtros(self):
        if not self.dados:
            return

        resultados = self.dados[:]

        termo = self.var_busca.get().strip()
        uf = self.var_uf.get()
        via = self.var_via.get()
        minimo_txt = self.var_min.get().strip()
        maximo_txt = self.var_max.get().strip()

        if termo:
            resultados = buscar_por_texto(
                resultados,
                "nome_pais_correto",
                termo
            )

        if uf != "Todas":
            resultados = filtrar_por_categoria(
                resultados,
                "UF",
                uf
            )

        if via != "Todas":
            resultados = filtrar_por_categoria(
                resultados,
                "Via_de_acesso",
                via
            )

        if minimo_txt or maximo_txt:
            try:
                minimo = int(minimo_txt) if minimo_txt else 0

                maximo = int(maximo_txt) if maximo_txt else max(
                    (reg["Chegadas"] for reg in self.dados),
                    default=0
                )

                if minimo < 0 or maximo < 0:
                    raise ValueError

                if minimo > maximo:
                    messagebox.showwarning(
                        "Intervalo inválido",
                        "O mínimo não pode ser maior que o máximo."
                    )
                    return

                resultados = filtrar_por_intervalo(
                    resultados,
                    "Chegadas",
                    minimo,
                    maximo
                )

            except ValueError:
                messagebox.showwarning(
                    "Valor inválido",
                    "Digite números inteiros não negativos nos campos de chegadas."
                )
                return

        self.resultados = resultados
        self._preencher_tabela(resultados)

        self.label_resultados.config(
            text=f"{len(resultados):,} registro(s) encontrado(s).".replace(",", ".")
        )

    def limpar_filtros(self):
        self.var_busca.set("")
        self.var_uf.set("Todas")
        self.var_via.set("Todas")
        self.var_min.set("")
        self.var_max.set("")

        self.resultados = self.dados[:]
        self._preencher_tabela(self.resultados)

        self.label_resultados.config(
            text=f"Exibindo todos os {len(self.dados):,} registros.".replace(",", ".")
        )

    def mostrar_top(self):
        if not self.dados:
            return

        maiores = obter_top_n(
            self.dados,
            "Chegadas",
            n=20,
            maiores=True
        )

        self.resultados = maiores
        self._preencher_tabela(maiores)

        self.label_resultados.config(
            text="Exibindo os 20 registros individuais com mais chegadas."
        )

    def _preencher_tabela(self, registros):
        self.tabela.delete(*self.tabela.get_children())

        for reg in registros:
            self.tabela.insert(
                "",
                "end",
                values=(
                    reg["nome_pais_correto"],
                    reg["UF"],
                    reg["Via_de_acesso"],
                    reg["mes"],
                    reg["ano"],
                    f'{reg["Chegadas"]:,}'.replace(",", "."),
                ),
            )

    def _atualizar_analises(self):
        linhas = [
            "RESUMO ESTATÍSTICO",
            "=" * 65,
            ""
        ]

        gerais = self.resumo["gerais"]

        linhas.extend([
            f'Registros analisados: {gerais["total_registros"]:,}'.replace(",", "."),
            f'Soma de chegadas: {gerais["soma_chegadas"]:,}'.replace(",", "."),
            f'Média por registro: {gerais["media_chegadas"]}',
            f'Maior registro: {gerais["max_chegadas"]:,}'.replace(",", "."),
            f'Menor registro: {gerais["min_chegadas"]:,}'.replace(",", "."),
            "",
            "TOP 10 PAÍSES COM MAIS CHEGADAS",
            "-" * 65,
        ])

        for pos, (categoria, info) in enumerate(
            self.resumo["top_10_paises_maiores"],
            start=1
        ):
            linhas.append(
                f'{pos}. {categoria}: {info["chegadas"]:,} chegadas ({info["percentual"]}%)'
                .replace(",", ".")
            )

        linhas.extend([
            "",
            "TOP 10 UFs",
            "-" * 65
        ])

        for pos, (categoria, info) in enumerate(
            self.resumo["top_10_ufs"],
            start=1
        ):
            linhas.append(
                f'{pos}. {categoria}: {info["chegadas"]:,} chegadas ({info["percentual"]}%)'
                .replace(",", ".")
            )

        linhas.extend([
            "",
            "INSIGHTS",
            "-" * 65
        ])

        linhas.extend(
            "• " + item for item in self.resumo["insights"]
        )

        self.texto_analise.configure(state="normal")
        self.texto_analise.delete("1.0", "end")
        self.texto_analise.insert("1.0", "\n".join(linhas))
        self.texto_analise.configure(state="disabled")

    def _mostrar_sucesso_relatorio(self):
        janela = tk.Toplevel(self.janela)
        janela.title("Relatório gerado")
        janela.geometry("460x320")
        janela.resizable(False, False)
        janela.configure(bg="#101916")
        janela.transient(self.janela)
        janela.grab_set()

        janela.update_idletasks()

        x = self.janela.winfo_rootx() + (
            self.janela.winfo_width() - 460
        ) // 2

        y = self.janela.winfo_rooty() + (
            self.janela.winfo_height() - 320
        ) // 2

        janela.geometry(f"460x320+{x}+{y}")

        conteudo = tk.Frame(
            janela,
            bg="#1a2922",
            highlightthickness=1,
            highlightbackground="#2a4035"
        )
        conteudo.pack(fill="both", expand=True, padx=15, pady=15)

        tk.Label(
            conteudo,
            text="✓",
            bg="#287653",
            fg="#ffffff",
            font=("Segoe UI", 25, "bold"),
            width=3,
            height=1
        ).pack(pady=(22, 12))

        tk.Label(
            conteudo,
            text="Relatório gerado!",
            bg="#1a2922",
            fg="#ffffff",
            font=("Segoe UI", 17, "bold")
        ).pack()

        tk.Label(
            conteudo,
            text="O arquivo foi criado com sucesso.",
            bg="#1a2922",
            fg="#a9c1b3",
            font=("Segoe UI", 9)
        ).pack(pady=(5, 18))

        arquivo = tk.Frame(
            conteudo,
            bg="#24372f",
            padx=15,
            pady=12
        )
        arquivo.pack(fill="x", padx=25)

        tk.Label(
            arquivo,
            text="ARQUIVO GERADO",
            bg="#24372f",
            fg="#91a99a",
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w")

        tk.Label(
            arquivo,
            text="📄  relatorio.txt",
            bg="#24372f",
            fg="#ffffff",
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", pady=(5, 3))

        tk.Label(
            arquivo,
            text="resultados/relatorio.txt",
            bg="#24372f",
            fg="#a9c1b3",
            font=("Segoe UI", 9)
        ).pack(anchor="w")

        tk.Button(
            conteudo,
            text="Concluir",
            command=janela.destroy,
            bg="#287653",
            fg="#ffffff",
            activebackground="#338c63",
            activeforeground="#ffffff",
            relief="flat",
            padx=35,
            pady=9,
            cursor="hand2",
            font=("Segoe UI", 9, "bold")
        ).pack(pady=20)

    def gerar_relatorio(self):
        if not self.dados:
            messagebox.showwarning(
                "Sem dados",
                "Carregue a base antes de gerar o relatório."
            )
            return

        try:
            gerar_relatorio(self.dados, self.resumo)

            self.status.config(
                text="Relatório TXT gerado em resultados/relatorio.txt."
            )

            self._mostrar_sucesso_relatorio()

        except Exception as erro:
            messagebox.showerror(
                "Erro no relatório",
                str(erro)
            )


def main():
    janela = tk.Tk()
    InterfaceTurismo(janela)
    janela.mainloop()


if __name__ == "__main__":
    main()
