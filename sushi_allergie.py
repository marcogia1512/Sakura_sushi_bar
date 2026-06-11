import json

def carica_menu(percorso: str) -> dict:
    try:
        with open(percorso, "r", encoding="utf-8") as f:
            menu = json.load(f)
            return menu
    except FileNotFoundError:
        print("File non trovato - verificare il percorso")
    except json.JSONDecodeError:
        print("JSON non valido")

def piatti_con_allergene(piatti: list, allergene: str) -> list:
    lista = []
    allergene = allergene.lower()
    for piatto in piatti:
        if allergene in [a.lower() for a in piatto["allergeni"]]:
            lista.append(piatto)
    return lista

def menu_a_rischio(menu_tipici: list, piatti_per_id: dict, allergene: str) -> list:
    lista = []
    for menu in menu_tipici:
        piatti_problematici = []
        for id_piatto in menu["composizione"]:
            piatto = piatti_per_id[id_piatto]
            if allergene in [p.lower() for p in piatto["allergeni"]]:
                piatti_problematici.append(piatto)
        if piatti_problematici:
            lista.append((menu,piatti_problematici))
    return lista


def main():
    dati = carica_menu("menu_sakura.json")
    allergene = input("Inserisci un allergene: ")
    piatti_per_id = {piatto["id"]: piatto for piatto in dati["piatti"]}
    piatti_problematici = piatti_con_allergene(dati["piatti"], allergene)
    menu_problematici = menu_a_rischio(dati["menu_tipici"], piatti_per_id, allergene)
    print("=== PIATTI DA EVITARE ===")
    if piatti_problematici:
        for piatto in piatti_problematici:
            print(f"  • {piatto['nome']}({piatto['categoria']}) — allergeni: {', '.join(piatto['allergeni'])}")
    else:
        print("Nessun piatto contiene questo allergene.")
    print("\n")
    print("=== MENU TIPICI DA EVITARE ===")
    if menu_problematici:
        for menu, piatti_menu in menu_problematici:
            print(f"  • {menu['nome']}(€{menu['prezzo']})\n      piatti problematici: {', '.join(p['nome'] for p in piatti_menu)}")
    else:
        print("Nessun menu contiene questo allergene.")

main()