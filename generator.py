from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
import os

PASTA_TEMPLATES = 'templates'
PASTA_OUTPUT = 'output'
NOME_IMAGEM = os.path.join(PASTA_TEMPLATES, 'base_natal.png')
NOME_PDF = 'Rifa_Natal_Final.pdf'

QUANTIDADE_TOTAL = 312 
LARGURA_TICKET = 6.3 * cm
ALTURA_TICKET = 6.0 * cm
ESPACO_ENTRE_X = 0.5 * cm 
ESPACO_ENTRE_Y = 0.5 * cm
AJUSTE_VERTICAL = 6.6 * mm 
TAMANHO_FONTE = 42

def gerar_grade_final():
    
    if not os.path.exists(NOME_IMAGEM):
        print(f"ERRO: A imagem base não foi encontrada em: {NOME_IMAGEM}")
        return
    
    os.makedirs(PASTA_OUTPUT, exist_ok=True)
    caminho_final_pdf = os.path.join(PASTA_OUTPUT, NOME_PDF)

    c = canvas.Canvas(caminho_final_pdf, pagesize=A4)
    largura_a4, altura_a4 = A4

    colunas = 3
    linhas = 4
    tickets_por_pagina = colunas * linhas
    largura_total_grade = (colunas * LARGURA_TICKET) + ((colunas - 1) * ESPACO_ENTRE_X)
    altura_total_grade = (linhas * ALTURA_TICKET) + ((linhas - 1) * ESPACO_ENTRE_Y)
    
    margem_x_inicial = (largura_a4 - largura_total_grade) / 2
    margem_y_inicial = (altura_a4 - altura_total_grade) / 2

    print(f"Iniciando geração de {QUANTIDADE_TOTAL} rifas...")

    for i in range(QUANTIDADE_TOTAL):
        numero_atual = i + 1
        
        indice_na_pagina = i % tickets_por_pagina
        coluna_atual = indice_na_pagina % colunas
        linha_atual = indice_na_pagina // colunas
        
        if i > 0 and indice_na_pagina == 0:
            c.showPage()

        x = margem_x_inicial + (coluna_atual * (LARGURA_TICKET + ESPACO_ENTRE_X))
        y = altura_a4 - margem_y_inicial - ALTURA_TICKET - (linha_atual * (ALTURA_TICKET + ESPACO_ENTRE_Y))

        c.drawImage(NOME_IMAGEM, x, y, width=LARGURA_TICKET, height=ALTURA_TICKET)
        c.setFont("Helvetica-Bold", TAMANHO_FONTE)
        centro_x = x + (LARGURA_TICKET / 2)
        centro_y = y + (ALTURA_TICKET / 2) - AJUSTE_VERTICAL 
        c.drawCentredString(centro_x, centro_y, str(numero_atual))
        c.setDash(3, 3)
        c.setStrokeColorRGB(0.7, 0.7, 0.7)
        c.rect(x, y, LARGURA_TICKET, ALTURA_TICKET, fill=0)
        c.setDash(1, 0)

    c.save()
    print(f"\n Sucesso! Arquivo salvo em: {caminho_final_pdf}")

if __name__ == "__main__":
    gerar_grade_final()