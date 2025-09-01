import tkinter as tk  # importa o módulo Tkinter e o renomeia como "tk" para facilitar o uso
from tkinter import ttk  # importa o módulo ttk, que fornece widgets mais modernos (não usado aqui, mas importado)

# Dados de exemplo (poderia vir de um CSV ou banco depois)
dados = {
    "são paulo": "Doca 12",
    "rio de janeiro": "Doca 7",
    "belo horizonte": "Doca 5",
    "curitiba": "Doca 3"
}  # dicionário com regiões em minúsculas como chaves e docas como valores


# Função que pesquisa no dicionário ignorando maiúsculas/minúsculas e espaços
def pesquisar():
    regiao = entrada.get().strip().lower()  # pega o texto digitado no Entry, remove espaços extras e converte para minúsculas
    resultado = dados.get(regiao, "Região não encontrada")  # busca a região no dicionário, retorna mensagem se não encontrar
    label_resultado.config(text=f"Resultado: {resultado}")  # atualiza o Label com o resultado da pesquisa
    
    regiao = entrada.get()  # pega novamente o texto digitado (essa linha é redundante e pode ser removida)
    resultado = dados.get(regiao, "Região não encontrada")  # busca novamente, sem tratamento de maiúsculas/minúsculas
    label_resultado.config(text=f"Resultado: {resultado}")  # atualiza novamente o Label (essa linha também é redundante)
 


# Criando a janela principal
janela = tk.Tk()  # cria a janela principal da aplicação
janela.title("Pesquisa de Doca por Região")  # define o título da janela
janela.geometry("400x300")  # tamanho mais proporcional e compacto


# Ajuste para centralizar a janela na tela
largura = 400
altura = 300
largura_tela = janela.winfo_screenwidth()
altura_tela = janela.winfo_screenheight()
posx = (largura_tela // 2) - (largura // 2)
posy = (altura_tela // 2) - (altura // 2)
janela.geometry(f"{largura}x{altura}+{posx}+{posy}")  # centraliza a janela

# Configuração de cores e fontes para melhorar a aparência
janela.configure(bg="#f0f0f0")  # cor de fundo suave


# Título
titulo = tk.Label(janela, text="Sistema de Pesquisa de Docas", font=("Arial", 16, "bold"))  # cria um Label com título
titulo.pack(pady=50)  # adiciona o Label na janela e define espaçamento vertical (padding)

# Campo de entrada
entrada = tk.Entry(janela, width=50)  # cria um campo de entrada de texto com 30 colunas de largura
entrada.pack(pady=30)  # adiciona o campo na janela e define um pequeno espaçamento vertical

# Botão de pesquisa
botao = tk.Button(janela, text="Pesquisar", command=pesquisar)  # cria um botão que chama a função "pesquisar" quando clicado
botao.pack(pady=5)  # adiciona o botão na janela com espaçamento vertical

# Resultado
label_resultado = tk.Label(janela, text="Resultado: ", font=("Arial", 12))  # cria um Label para mostrar o resultado da pesquisa
label_resultado.pack(pady=10)  # adiciona o Label na janela com espaçamento vertical

# Loop da interface
janela.mainloop()  # inicia o loop principal do Tkinter, mantendo a janela aberta e interativa

