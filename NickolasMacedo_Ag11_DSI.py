import colorama 
import random 

estado = ["Crítico", "Baixo", "Médio", "Alto", "Muito Alto(alerta)"]

def estado_aleatorio():
    return random.choice(estado)

def cor(estado):

    if estado == "Crítico":
       print(colorama.Fore.RED + "Crítico") 
    elif estado == "Baixo":
        print(colorama.Fore.YELLOW + "Baixo")
    elif estado == "Médio":
        print(colorama.Fore.GREEN + "Médio")
    elif estado == "Alto":
        print(colorama.Fore.CYAN + "Alto")
    elif estado == "Muito Alto(alerta)":
        print(colorama.Fore.BLUE + "Muito Alto(alerta)")

def resetar_cor():
    print(colorama.Style.RESET_ALL)

print("Simulação de monitoramento do nível da água ")
print("Estado do nível da água: ")
cor(estado_aleatorio())
resetar_cor()

