
choix = 0
solde = 5000
depots = 0
retraits = 0
virements = 0

pin_correct = "1234"
tentatives = 3
while tentatives > 0:
    pin = input("Entrez votre code PIN :")

    if pin == pin_correct:
        print(" ✅ Acces autorise !")
        break
    else:
        tentatives -= 1
        print(f" ❌ PIN incorrect.Il vous reste {tentatives} tentatives.")

    if tentatives == 0:
        print(" 🔐 Compte bloque !")
        exit()    
        _

while choix != 6:
    print("******Voici votre MENU **************")
    print("*    1. Consulter le solde          *")
    print("*    2. Faire un depot              *")
    print("*    3. Faire un Retraits            *")
    print("*    4. Faire un virement           *")
    print("*    5. Voir le nombre d'operation  *")
    print("*    6. Quiter                      *")
    print("+++++++++++++++++++++++++++++++++++++")


    try:
        choix = int(input("Votre choix :"))
    except ValueError:
        print("Erreur: Veuillez entrer un numero entre 1 et 6.\n")
        continue


    match choix:
        case 1:
            print("Votre solde est :",solde,"gourdes\n")
          
        case 2:
             try:

                 montant = int(input("Montant a deposer:"))
                 if montant <= 0:
                    print("Montant invalid\n")
                 else:
                    solde = solde + montant
                    depots = depots + 1
                    print("Depot effectuer")
                    print("Nouveau solde :",solde,"gourdes\n")

             except ValueError:
              print("Erreur veuillez entrer un montant numerique\n")
               
        case 3:
            try:

               montant = int(input("Montant a retire :"))
               if montant <=0:
                print("Montant invalide")
               elif montant > solde:
                print("Solde insuffisant\n")
               elif montant > 20000:
                print("Limite de retraits depassee\n")
               else:
                solde = solde - montant
                retraits = retraits + 1

                print("Retrait effectue\n")
                print("Nouveau solde :",solde,"gourdes")            
            except ValueError:
                print("Erreur : Veuillez entrer un montant numerique.\n")
        
            
        case 4:
            try:
               
              montant = int(input("Montant a transfere:"))

              if montant <= 0:
                print("Montant invalide\n")
                continue
              
              frais = montant * 0.02
              total = montant + frais

              if total > solde:
                 print("Virement impossible\n")
                 continue
              solde = solde - total
              virements = virements + 1

              print("Virement effectuer\n")
              print("Frais :", frais, "gourdes")
              print("Nouveau solde :",solde, "gourdes") 

            except ValueError:
             print("Erreur : Veuillez entrer un montant numerique :\n")           
            
        case 5:
            print("======= NOMBRE D'OPERATIONS=======")
            print("Nombre de depots :", depots)
            print("Nombre de retraits :", retraits)
            print("Nombre de virements :", virements)


        case 6:

             print("Solde final :", solde, "gourdes")
             print("Merci d'avoir utiliser notre service ")
           
        case _:
            print("Choix invalide\n")         
                        
