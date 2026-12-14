# Trabalho-ED — Sistema de Análise de Dados do Turismo no Brasil

**Importação, consulta e análise de dados sobre o turismo internacional no Brasil.**

## Sobre o projeto

Este projeto foi desenvolvido como trabalho final da disciplina de Estruturas de Dados, do curso de Análise e Desenvolvimento de Sistemas (ADS), do Instituto Federal do Maranhão (IFMA) – Campus Grajaú.

O sistema tem como objetivo processar e analisar dados relacionados ao turismo no Brasil, utilizando informações sobre chegadas de turistas internacionais.

A aplicação permite importar e armazenar dados, realizar consultas, aplicar filtros, calcular estatísticas e gerar relatórios. O projeto também conta com uma interface gráfica desktop desenvolvida com Tkinter.

## Funcionalidades

### 1. Importação e armazenamento

- Leitura de arquivos CSV.
- Processamento e organização dos registros.
- Armazenamento dos dados em listas de dicionários.

### 2. Consultas

- Busca de registros.
- Filtragem de informações.
- Pesquisa por país e outros critérios.
- Ordenação dos resultados.

### 3. Estatísticas e análise de dados

- Quantidade total de registros.
- Cálculo de soma e média.
- Identificação de valores máximos e mínimos.
- Frequência e distribuição de informações.
- Análise comparativa dos dados.
- Classificação e geração de rankings.

### 4. Relatórios

- Geração de relatórios em arquivo TXT.
- Organização de informações estatísticas.
- Apresentação dos resultados das consultas e análises.

### 5. Interface gráfica

- Visualização de indicadores gerais.
- Pesquisa e consulta de registros.
- Aplicação de filtros.
- Visualização de rankings.
- Geração de relatórios.

## Demonstração do sistema

### 1. Tela inicial

Apresenta a tela principal do sistema, permitindo acessar as funcionalidades de consulta, análise de dados e geração de relatórios.

![Tela inicial](docs/imagens/Tela-inicial.png)

### 2. Tela de consultas

Permite realizar consultas nos dados turísticos, utilizando opções de pesquisa e filtros para localizar informações específicas.

![Tela de consultas](docs/imagens/consulta.png)

### 3. Tela de análise de dados

Apresenta os resultados das análises estatísticas, facilitando a interpretação dos dados e a identificação de informações relevantes sobre o turismo no Brasil.

![Tela de análise](docs/imagens/analise.png)

### 4. Relatório gerado

Demonstra o resultado da geração de relatórios, reunindo informações e resultados das consultas e análises realizadas pelo sistema.

![Relatório gerado](docs/imagens/gerado.png)

## Tecnologias utilizadas

- Python 3
- Tkinter
- Arquivos CSV
- Git
- GitHub

O projeto prioriza a utilização de recursos nativos do Python e a aplicação prática dos conceitos estudados na disciplina.

## Base de dados

A base de dados utilizada contém informações sobre chegadas de turistas internacionais ao Brasil.

Entre os campos disponíveis estão:

- Via de acesso;
- Unidade da Federação (UF);
- País de origem;
- Mês;
- Ano;
- Quantidade de chegadas.

## Estrutura de pastas

```text
Trabalho-ED/
│
├── dados/
│   └── original/
│       └── chegadas_2025.csv
│
├── docs/
│   └── imagens/
│       ├── Tela-inicial.png
│       ├── consulta.png
│       ├── analise.png
│       └── gerado.png
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── interface.py
│   ├── importacao.py
│   ├── consultas.py
│   ├── estatisticas.py
│   └── relatorio.py
│
├── resultados/
│   └── relatorio.txt
│
└── README.md
```

## Organização dos módulos

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Executa o sistema pelo terminal. |
| `interface.py` | Apresenta a interface gráfica com Tkinter. |
| `importacao.py` | Importa e organiza os dados turísticos. |
| `consultas.py` | Realiza pesquisas e filtros. |
| `estatisticas.py` | Calcula indicadores e estatísticas. |
| `relatorio.py` | Gera relatórios com os resultados. |

## Como executar o projeto

### 1. Pré-requisitos

- Python 3 instalado.
- Git instalado (opcional).

### 2. Clonar o repositório

```bash
git clone https://github.com/monteiroa/trabalho-ED.git
```

### 3. Acessar a pasta do projeto

```bash
cd trabalho-ED
```

### 4. Executar pelo terminal

```bash
python -m src.main
```

### 5. Executar a interface gráfica

```bash
python -m src.interface
```

## Estruturas de dados utilizadas

Durante o desenvolvimento, são aplicados conceitos fundamentais da disciplina de Estruturas de Dados, como:

- Listas;
- Dicionários;
- Busca de registros;
- Filtragem de dados;
- Algoritmos de ordenação;
- Percorrimento e processamento de coleções.

## Objetivo acadêmico

Aplicar, na prática, os conhecimentos adquiridos na disciplina de Estruturas de Dados, utilizando uma base de dados real para desenvolver operações de importação, armazenamento, consulta e análise de informações.

---

**Instituição:** Instituto Federal do Maranhão (IFMA) – Campus Grajaú.

**Curso:** Análise e Desenvolvimento de Sistemas (ADS).

**Disciplina:** Estruturas de Dados.

**Repositório:** [github.com/monteiroa/trabalho-ED](https://github.com/monteiroa/trabalho-ED)