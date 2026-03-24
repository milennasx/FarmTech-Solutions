fazendas = []
areas = []
insumos = []

while True:
    print("\n--- SISTEMA FARMTECH ---")
    print("1. Cadastrar Plantação")
    print("2. Ver Tudo")
    print("3. Apagar uma")
    print("4. Sair")
    
    opcao = input("Escolha: ")

    if opcao == "1":
        nome = input("Nome da Fazenda: ")
        tipo = input("Cultura: [1] Cana [2] Manga: ")

        if tipo == "1":
            largura = float(input("Largura (m): "))
            comprimento = float(input("Comprimento (m): "))
            resultado_area = largura * comprimento
            ruas = int(input("Total de ruas: "))
            tamanho_rua = float(input("Tamanho da rua: "))
            total_insumo = (ruas * tamanho_rua) * 0.5
        else:
            raio = float(input("Raio (m): "))
            resultado_area = 3.14 * (raio * raio)
            total_insumo = resultado_area * 0.2

        fazendas.append(nome)
        areas.append(resultado_area)
        insumos.append(total_insumo)
        print("Salvo!")

    elif opcao == "2":
        for i in range(len(fazendas)):
            print(f"ID: {i} | {fazendas[i]} | Área: {areas[i]}m2 | Insumo: {insumos[i]}L")

    elif opcao == "3":
        id_apagar = int(input("ID para apagar: "))
        fazendas.pop(id_apagar)
        areas.pop(id_apagar)
        insumos.pop(id_apagar)
        print("Apagado!")

    elif opcao == "4":
        break