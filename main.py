login_salvo = "admin_ti"
senha_salva = "Sistema@123"

login = input("Digite o seu email: ")
senha = input("Digite sua senha: ")

if login == login_salvo and senha == senha_salva:
    print("Acesso Concedido. Bem-vindo ao Painel de Controle.")
elif login == "guest" or  senha == "123456":
   print("Acesso Negado: Credenciais de baixo risco ou padrão de segurança.")
else:
    print("Erro de Acesso: Login ou Senha inválidos.")

