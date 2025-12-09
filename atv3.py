softwares_criticos = ["ERP", "Banco de Dados SQL", "Firewall"]

software_novo = input("Digite o software novo para ser instalado: ")

if software_novo in softwares_criticos:
    print("Atenção: Este software é crítico e já está instalado. Nenhuma alteração é necessária.")
else:
    print("A instalação será iniciada!")
    softwares_criticos.append(software_novo)


print(f"Lista de softwares já instalados e em processo de instalação: ",softwares_criticos)