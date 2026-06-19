import json
import string
import random
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def gerador_senha(len_pass = 12):
    ascii_options = string.ascii_letters
    number_options = string.digits
    punt_options = string.punctuation
    options = ascii_options + number_options + punt_options

    senha = ''
    for i in range(0, len_pass):
        digit = random.choice(options)
        senha += digit
    return senha

def exportar_pdf(lista_senhas, nome_arquivo='senhas.pdf'):
    arquivo_pdf = canvas.Canvas(nome_arquivo, pagesize=A4)

    largura, altura = A4
    y = altura - 50
    arquivo_pdf.setFont('Helvetica-Bold', 16)
    arquivo_pdf.drawString(50, y, 'Lista de Senhas')
    y -= 40

    arquivo_pdf.setFont('Helvetica', 12)

    for item in lista_senhas:
        arquivo_pdf.drawString(50, y, f"URL: {item['URL']}")
        y -= 20
        arquivo_pdf.drawString(50, y, f"Usuário: {item['Usuário']}")
        y -= 20
        arquivo_pdf.drawString(50, y, f"Senha: {item['Senha']}")
        y -= 40
        if y < 80:
            arquivo_pdf.showPage()
            arquivo_pdf.setFont('Helvetica', 12)
            y = altura - 50
    arquivo_pdf.save()
    

lista_senhas = []
while True: 
    dados_senha = {}

    escolha_digitos = input("Quantos digitos na senha? ")
    dados_senha['URL'] = input("Digite o URL ou Local da senha: ")
    dados_senha['Usuário'] = input('Digite o usuário: ')

    if escolha_digitos.isdigit():
        senha_gerada = gerador_senha(int(escolha_digitos))
        print(f"Senha gerada: {senha_gerada}")
        dados_senha['Senha'] = senha_gerada
    else:    
        print("Valor inválido, usando 8 digitos.")
        senha_gerada = gerador_senha(8)
        print(f"Senha gerada: {senha_gerada}")
        dados_senha['Senha'] = senha_gerada
    
    lista_senhas.append(dados_senha)
    

    opcao = input('Deseja continuar? [S/N]').strip()[0]
    if opcao in 'Nn':
        break

with open('senhas.json', 'w', encoding='utf-8') as arquivo:
    json.dump(lista_senhas, arquivo, indent=4, ensure_ascii=False)

exportar_pdf(lista_senhas)
