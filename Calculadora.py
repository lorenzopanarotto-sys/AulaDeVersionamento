# =====================
# CALCULADORA EM PYTHON
# Operações Básicas
# ======================



def soma(a,b):
    return a+b

def subtracao(a,b):
    return a-b

def divisao(a,b):
    if b == 0:
        return "Divi0"
   
    else: return a/b

def multiplicacao(a,b):
    return a*b

def exponent(a,b):
    return a**b


def porcent(a,b):
    return (a * b / 100)

while True:
    print("\n=======Calculadora=======\n")
    print("Soma: 1\n")
    print("Multiplicação : 2\n")
    print("Divisão : 3\n")
    print("Subtração : 4\n")
    print("Exponenciação : 5\n")
    print("Porcentagem : 6\n")
    print("Sair : 0\n")
    opcao = int(input("Escolha a operação: \n"))
        
        
        
    if opcao == 0:
        break
    
    nun1 = float(input("Digite o primeiro numero:\n"))
    nun2 = float(input("Digite o segundo numero:\n"))    
    


    
    if opcao == 1:
            
            resultado = soma (nun1,nun2) 
            print(f"resultado = {resultado}\n")
            
    elif opcao == 2:
            resultado = multiplicacao (nun1,nun2) 
            print(f"resultado = {resultado}\n")
            
    elif opcao == 3:
            resultado = divisao (nun1,nun2) 
            print(f"resultado = {resultado}\n")
            
    elif opcao == 4:
            resultado = subtracao (nun1,nun2) 
            print(f"resultado = {resultado}\n")
            
            
    elif opcao == 5:
            resultado = exponent (nun1,nun2) 
            print(f"resultado = {resultado}\n")
            
            
            
    elif opcao == 6:
            resultado = porcent (nun1,nun2) 
            print(f"resultado = {resultado} %\n")