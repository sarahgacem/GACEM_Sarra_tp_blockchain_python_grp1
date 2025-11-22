# main.py
from blockchain import Blockchain

def afficher_blockchain(chain: Blockchain):
    print("\n============================")
    print("      CONTENU BLOCKCHAIN")
    print("============================\n")
    for block in chain.chain:
        print(block)
    print("Chaîne valide :", chain.is_chain_valid())


def main():
    blockchain = Blockchain(difficulty=3)

    while True:
        print("\n--- MENU ---")
        print("1. Ajouter un bloc")
        print("2. Afficher la blockchain")
        print("3. Modifier manuellement un bloc (tampering)")
        print("4. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            data = input("Données à enregistrer : ")
            blockchain.add_block(data)
            print("Bloc ajouté avec succès.")

        elif choix == "2":
            afficher_blockchain(blockchain)

        elif choix == "3":
            index = int(input("Index du bloc à modifier : "))
            new_data = input("Nouvelle donnée : ")

            if 0 <= index < len(blockchain.chain):
                blockchain.chain[index].data = new_data
                blockchain.chain[index].hash = blockchain.chain[index].compute_hash()
                print("Bloc modifié. Vérifiez la validité dans l'affichage.")
            else:
                print("Index invalide.")

        elif choix == "4":
            break

        else:
            print("Choix incorrect.")


if __name__ == "__main__":
    main()
