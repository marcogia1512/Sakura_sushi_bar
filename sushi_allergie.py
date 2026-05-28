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
    ...

def main():
    ...