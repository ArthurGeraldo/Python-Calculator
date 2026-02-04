#IMPORTAÇÃO
import os

#FUNÇÃO
    #- LIMPAR TERMINAL
def limpar():
    os.system("cls")

    #- VOLTAR PARA MENU
def voltar():
    print("*ENTER PARA VOLTAR*")
    input("")

#VÁRIAVEL
valor = 0
resultado = 0

#MENU
while True:
    try:
        limpar()

        #CALCULADORA PYTHON
        print(f"""
        {"-"*30}
        {"*CALCULADORA*".center(30)}
        {"-"*30}
        {"[+] - SOMAR"}
        {"[-] - SUBTRAIR"}
        {"[*] - MULTIPLICAR"}
        {"[/] - DIVIDIR"}
        {"-"*30}
        """)
        calcular = str(input(""))
        
        #SOMA
        if calcular == "+":
            limpar()
            print("INSIRA VALOR PARA SOMAR...")
            valor = float(input())
            operador = float(input("+\n"))
            resultado = valor + operador
            print("-"*30,f"\n|{resultado}|")
            voltar()

        #SUBTRAÇÃO
        elif calcular == "-":
            limpar()
            print("INSIRA VALOR PARA SUBTRAIR...")
            valor = float(input())
            operador = float(input("-\n"))
            resultado = valor - operador
            print("-"*30,f"\n|{resultado}|")
            voltar()

        #MULTIPLICAÇÃO
        elif calcular == "*":
            limpar()
            print("INSIRA VALOR PARA MULTIPLICAR...")
            valor = float(input())
            operador = float(input("*\n"))
            resultado = valor * operador
            print("-"*30,f"\n|{resultado}|")
            voltar()

        #DIVIDIR
        elif calcular == "/":
            limpar()
            print("INSIRA VALOR PARA DIVIDIR...")
            valor = float(input())
            operador = float(input("/\n"))
            resultado = valor / operador
            print("-"*30,f"\n|{resultado}|")
            voltar()
        
        #ERROR DIVISAO POR ZERO
    except ZeroDivisionError:
        print("-"*30,"\n*ERROR* NÃO É POSSIVEL DIVIDIR POR ZERO.")
        voltar()
            
        #VALOR ERRADO
    except ValueError:
        print("*ERROR* INSIRA UM VALOR VÁLIDO:")
        voltar()