# Automated Raffle Generator (Gerador de Bilhetes Serializados)

Este projeto foi desenvolvido para resolver um desafio real de produtividade no ambiente de trabalho: a necessidade de gerar centenas de bilhetes de rifa numerados individualmente, com precisão milimétrica, para impressão em folhas A4.

Em vez de criar manualmente cada bilhete em editores de imagem (um processo lento e suscetível a erros), este script em **Python** automatiza a diagramação em grade, a numeração sequencial e a exportação direta para um arquivo PDF pronto para impressão.

## 🚀 Funcionalidades

* **Automação de Grade:** Calcula automaticamente a posição de cada bilhete em uma grade $3 \times 4$ por página A4.
* **Numeração Dinâmica:** Gera sequencialmente o número de cada bilhete, centralizando o texto com base nas dimensões do ticket.
* **Ajuste Fino:** Parâmetros configuráveis para margens, espaçamentos e correções verticais para garantir a precisão na impressão.
* **Marcação de Corte:** Inclusão de bordas pontilhadas automáticas para facilitar o acabamento manual.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **ReportLab:** Biblioteca especializada na geração e manipulação de documentos PDF complexos via código.
* **Módulo OS:** Utilizado para a gestão de arquivos e verificação de dependências locais.

## 🧠 Lógica e Algoritmo

O núcleo do script utiliza lógica de coordenadas cartesianas para posicionar elementos. Como o `ReportLab` define a origem $(0,0)$ no canto inferior esquerdo, o algoritmo traduz o índice do loop em posições de grade utilizando operadores matemáticos:

* **Cálculo da Coluna:** $i \pmod{\text{colunas}}$
* **Cálculo da Linha:** $i // \text{colunas}$ (divisão inteira)

Essa abordagem garante que, independentemente da quantidade total de rifas (sejam 10 ou 1.000), a diagramação permaneça consistente e a paginação ocorra de forma automática ao atingir o limite de 12 tickets por página.

## 📋 Como utilizar

1.  **Pré-requisitos:**
    Instale a biblioteca necessária via terminal:
    ```bash
    pip install reportlab
    ```

2.  **Configuração Inicial:**
    * Adicione a imagem de fundo desejada na pasta raiz com o nome `base_natal.png` (ou altere a variável `NOME_IMAGEM` no script).
    * Ajuste a variável `QUANTIDADE_TOTAL` conforme a sua necessidade.

3.  **Execução:**
    ```bash
    python nome_do_arquivo.py
    ```

## 📈 Impacto e Resultados

A implementação desta ferramenta reduziu o tempo de execução da tarefa de **várias horas de trabalho manual para poucos segundos de processamento**. Além do ganho de tempo, a automação eliminou 100% dos erros humanos de numeração duplicada ou incorreta, garantindo a integridade visual e funcional dos impressos do escritório.
Resultado:
---
*Este projeto faz parte do meu portfólio de automação e desenvolvimento em Python.*