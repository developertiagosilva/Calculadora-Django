from django.shortcuts import render

def calculadora(request):
    resultado = None
    erro = None

    if request.method == "POST":
        try:
            num1 = float(request.POST.get("num1", 0))
            num2 = float(request.POST.get("num2", 0))
            opcao = request.POST.get("opcao")

            if opcao == "soma":
                resultado = num1 + num2
            elif opcao == "subtrair":
                resultado = num1 - num2
            elif opcao == "multiplicar":
                resultado = num1 * num2
            elif opcao == "dividir":
                if num2 == 0:
                    erro = "Erro: Divisão por zero!"
                else:
                    resultado = num1 / num2
            else:
                erro = "Opção inválida."
        except ValueError:
            erro = "Por favor, insira números válidos."

    context = {
        "resultado": resultado,
        "erro": erro
    }
    return render(request, "app/calculadora.html", context)