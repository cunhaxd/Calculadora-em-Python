import customtkinter as ctk

# Configuração do aspeto geral
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class CalculadoraUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        # --- Configurações da Janela ---
        self.title("Calculadora")
        self.geometry("320x450")
        self.resizable(False, False)

        # Configurar a grelha
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure((1, 2, 3, 4, 5), weight=1)

        # --- Ecrã ---
        self.ecra = ctk.CTkEntry(self, height=60, font=("Arial", 30), justify="right")
        self.ecra.grid(row=0, column=0, columnspan=4, padx=10, pady=(20, 10), sticky="nsew")

        # --- Lista de Botões ---
        botoes = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]

        # --- Criar os botões ---
        for (texto, linha, coluna) in botoes:
            cor_fundo = ["#1f538d", "#14375e"] # Azul normal
            
            if texto in ['/', '*', '-', '+', '=']:
                cor_fundo = ["#285a43", "#1a3b2c"] # Verde
            elif texto == 'C':
                cor_fundo = ["#b83030", "#8a2424"] # Vermelho

            botao = ctk.CTkButton(self, text=texto, font=("Arial", 24), 
                                  fg_color=cor_fundo[0], hover_color=cor_fundo[1],
                                  command=lambda t=texto: self.clique_botao(t))
            botao.grid(row=linha, column=coluna, padx=5, pady=5, sticky="nsew")

    # --- O Cérebro da Calculadora ---
    def clique_botao(self, valor):
        # Se for para limpar o ecrã
        if valor == 'C':
            self.ecra.delete(0, 'end')
        
        # Se for para calcular o resultado
        elif valor == '=':
            try:
                # Pega no que está escrito no ecrã
                expressao = self.ecra.get()
                
                # O eval() resolve a expressão matemática automaticamente
                resultado = eval(expressao)
                
                # Limpa o ecrã e mostra o resultado
                self.ecra.delete(0, 'end')
                self.ecra.insert('end', str(resultado))
            
            except ZeroDivisionError:
                # Impede que o programa rebente se tentares dividir por zero
                self.ecra.delete(0, 'end')
                self.ecra.insert('end', "Erro: / por 0")
            except Exception:
                # Apanha qualquer outro erro (ex: clicar em "=" sem números)
                self.ecra.delete(0, 'end')
                self.ecra.insert('end', "Erro")
                
        # Se for um número ou operação normal
        else:
            # Apaga mensagens de erro se existirem antes de escrever o novo número
            if self.ecra.get() in ["Erro: / por 0", "Erro"]:
                self.ecra.delete(0, 'end')
                
            self.ecra.insert('end', valor)

if __name__ == "__main__":
    app = CalculadoraUI()
    app.mainloop()