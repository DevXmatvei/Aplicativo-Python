import customtkinter as ctk

# Configurações de Aparencia
ctk.set_appearance_mode('dark')

# Criação das funções de funcionalidades
def login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    # Verificar
    if usuario == 'Guilherme' and senha == '1234':
        app = ctk.CTk()
        app.title('Sistema de Login Segunda Pagina')
        app.geometry('300x300')

        # Iniciar Janela Segunda Pagina
        app.mainloop()
    else:
        resultado_login.configure(text='Login Invalido', text_color='red')


# Criação da Janela Principal
app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')

# Criação de Campos

# label
label_usuario = ctk.CTkLabel(app,text="Usuario:")
label_usuario.pack(pady=10)
# entry
campo_usuario = ctk.CTkEntry(app,placeholder_text="Digite seu Usuario")
campo_usuario.pack(pady=10)

label_senha = ctk.CTkLabel(app,text='Senha')
label_senha.pack(pady=10)

campo_senha = ctk.CTkEntry(app, placeholder_text="Digite sua Senha", show='*')
campo_senha.pack(pady=10)

# button
button = ctk.CTkButton(app,text='Login', command=login)
button.pack(pady=10)
# Fedbaack de Login
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10) 


# Iniciar a Aplicação
app.mainloop()