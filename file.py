import random
Accounts = {}
balance = 0

def CreateAccount():
    code = random.randrange(10000,100000)
    nom = input("enter Votre Nom")
    balance = 0
    Accounts[code] = {
        "nom":nom,
        "balance": balance,
        "logs": []
    }
    print(Accounts)
    print("Ajouter Avec Sucess....")
def show_balance():
    code = int(input("enter votre Numero De compte"))
    for key,value in Accounts.items():
        if code in Accounts.keys():
            print(f"Bonjour {value['nom']} Votre Numero de Compte Est {key} Votre Balance Est {value['balance']}Dhs")
        else :
            print(f"ce Numero de Compte {code} n'exit pas ")

def deposit():
    code = int(input("enter Votre Numero De compte :"))
    montant = int(input("combien tu veux deposer ? : "))
    for key,value in Accounts.items():
        if code in Accounts.keys():
            Accounts[code]['balance'] = value['balance'] + montant
            Accounts[code]['logs'].append(["depot",montant])
        else:
            print(f"ce Numero de Compte {code} n'exit pas ")


    print(f"Depot Avec Success....")
    print(f"Votre Compte Est debit de {montant}Dhs ")
    print(Accounts)
def withdraw():
    code = int(input("enter Votre Numero De compte :"))
    montant = int(input("combien tu veux retrait ? : "))
    for key, value in Accounts.items():
        if code in Accounts.keys():
            if value['balance'] > montant:
                Accounts[code]['balance'] = value['balance'] - montant
                Accounts[code]['logs'].append(["Retrait", montant])
                print(f"retrait Avec Sucess....")
                print(f"Vous Avez Fait Un Retrait De {montant}Dhs ")
            else :
                print("Solde insuffisant")
        else :
            print(f"ce Numero de Compte {code} n'exit pas ")


def logs():
    code = int(input("enter Votre Numero De compte :"))
    for key, value in Accounts.items():
        if code in Accounts.keys():
            print(f"{Accounts[code]['logs']}")
def Quitter():
    print("good Bye")
    exit()


while True:

        print("====== Bank System ======")

        print("1. Consulter le solde")
        print("2. Déposer de l'argent")
        print("3. Retirer de l'argent")
        print("4. Voir l'historique")
        print("5. Create Account")
        print("6. Quitter")
        print("=========================")
        while True:
            choix = int(input("choisir de 1 a 6"))
            if 1 <= choix  <= 6:
                break


        if choix == 1:
            show_balance()
        elif choix == 2:
            deposit()
        elif choix == 3:
            withdraw()
        elif choix == 4:
            logs()
        elif choix == 5:
            CreateAccount()
        else :
            Quitter()
