

def soma(a,b):
    return a + b
def subtrair(a,b):
    return a - b
def multiplicar(a,b):
    return a * b
def dividir(a,b):
    if b == 0:
        return "Erro: Divisão por zero"
    return a / b


while True:
    print("[1] Somar ")
    print("[2] Subtrair ")
    print("[3] Multiplicar ")
    print("[4] Dividir ")
    print("[5] Sair")

    

    opcao = input("escolha uma opção: ")

    if opcao == "5":
        print("Sair")
        break

    if opcao in ["1", "2", "3", "4"]:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if opcao == "1":
            print(f"Somando {soma(num1,  num2):.2f} o resultado é")
        elif opcao == "2":
            print(f"Subtraindo {subtrair(num1, num2):.2f}")
        elif opcao == "3":
            print(f"Multiplicando {multiplicar(num1, num2):.2f}")
        elif opcao == "4": 
            resultado = dividir(num1, num2)
            if isinstance(resultado, str):
                print(resultado)
            else:
                print(f"Resultado da divisão: {resultado:.2f}")
    else:
        print("Opção invaluda, tente novamente")


