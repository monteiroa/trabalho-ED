
# Trabalho-ED — Sistema de Análise de Dados do Turismo no Brasil

## Sobre o projeto

Este projeto foi desenvolvido como trabalho final da disciplina de Estruturas de Dados, do curso de Análise e Desenvolvimento de Sistemas (ADS), do Instituto Federal do Maranhão (IFMA) – Campus Grajaú.

O sistema tem como objetivo processar e analisar dados relacionados ao turismo no Brasil, utilizando informações sobre chegadas de turistas internacionais.

A aplicação permite importar e armazenar dados, realizar consultas, aplicar filtros, calcular estatísticas e gerar relatórios com informações extraídas da base de dados.

O sistema é desenvolvido em Python e executado pelo terminal, aplicando conceitos de estruturas de dados e algoritmos estudados na disciplina.

## Funcionalidades

### 1. Importação e armazenamento
- Leitura de arquivos CSV.
- Processamento e organização dos registros.
- Armazenamento dos dados em listas de dicionários.

### 2. Consultas
- Busca de registros.
- Filtragem de informações.
- Ordenação dos resultados.

### 3. Estatísticas e análise de dados
- Quantidade total de registros.
- Cálculo de soma e média.
- Identificação de valores máximos e mínimos.
- Frequência e distribuição de informações.
- Análise comparativa dos dados.
- Identificação de padrões.

### 4. Relatórios
- Geração de relatórios.
- Organização de informações estatísticas.
- Apresentação dos resultados das consultas e análises.

## Tecnologias utilizadas

- Python 3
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

## Como executar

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

### 4. Executar o sistema

Na pasta raiz do projeto, execute:

```bash
python -m src.main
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

**Repositório:** https://github.com/monteiroa/trabalho-ED

## Interface gráfica (Tkinter)

O projeto também possui uma interface desktop feita com Tkinter, utilizando os módulos existentes de importação, consultas, estatísticas e relatórios.

Para abrir a interface, execute na pasta raiz do projeto:

```bash
python -m src.interface
```

A interface permite visualizar indicadores gerais, consultar registros por país, UF, via de acesso e intervalo de chegadas, visualizar rankings e gerar o relatório TXT.

O modo de execução pelo terminal continua disponível:

```bash
python -m src.main
```
# Trabalho-ED — Análise de Dados de Turismo

Projeto acadêmico desenvolvido em Python para importação, armazenamento, consulta, análise estatística e geração de relatórios a partir de dados de turismo.

O sistema utiliza estruturas de dados, principalmente listas e dicionários, para organizar e processar os registros turísticos. Também possui uma interface gráfica desenvolvida com Tkinter.

## Funcionalidades

- Importação e armazenamento dos dados turísticos.
- Consultas e pesquisas nos registros.
- Filtros por país, estado, categoria e intervalo.
- Cálculos estatísticos e análise exploratória de dados (EDA).
- Classificação e ranking dos resultados.
- Geração de relatórios.
- Interface gráfica para facilitar a utilização do sistema.

## Tecnologias utilizadas

- Python 3
- Tkinter
- CSV
- Bibliotecas padrão do Python

## Estrutura de pastas

```text
Trabalho-ED/
│
├── dados/
│   └── original/
│       └── dados_turismo.csv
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
├── relatorios/
│
├── README.md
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

### 1. Clonar o repositório

```bash
git clone https://github.com/monteiroa/trabalho-ED.git
```

### 2. Entrar na pasta

```bash
cd trabalho-ED
```

### 3. Executar pelo terminal

```bash
python -m src.main
```

### 4. Executar a interface gráfica

```bash
python -m src.interface
```

## Objetivo acadêmico

O projeto tem como objetivo aplicar os conceitos de Estruturas de Dados por meio da organização, manipulação, consulta e análise de informações relacionadas ao turismo.

## Repositório

[GitHub — Trabalho-ED](https://github.com/monteiroa/trabalho-ED)