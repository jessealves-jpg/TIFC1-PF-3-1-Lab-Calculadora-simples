# Mini projeto aula Python Generation Brasil
# Professor Indio Medeiros
continuar = "s"

while continuar == "s":
    print ("=== CALCULADORA ===")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")

    operacao = input("Escolha uma operação: ")
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))

    if operacao == "1":
        resultado = numero1 + numero2
        print("Resultado: " + str(resultado))    
    elif operacao == "2":
        resultado = numero1 - numero2
        print("Resultado: " + str(resultado))
    elif operacao == "3":    
        resultado = numero1 * numero2
        print("Resultado: " + str(resultado))
    elif  operacao == "4":
        if numero2 == 0:
            print("Não é possível dividir por zero.")
        else:
            resultado = numero1 / numero2
            print("Resultado: " + str(resultado))
    else:
        print("Operação inválida.")  

  
    continuar = input ("Deseja fazer outra operação? (s/n): ")

print("Calculadora encerrada.")

   
