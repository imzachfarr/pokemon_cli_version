import pokedex
import random

debug = True


class Player:
    def __init__(self, name):
        self.name = name
        self.party = [] 
        self.party_max_size = 6

class Rival:
    def __init__(self, rival_name="Gary"):
        self.name = rival_name
        self.party = []
        self.party_max_size = 6

def enter_to_continue():
    input("Continue...")

def build_starter(species: dict, level: int = 5) -> dict:
    max_hp = 20
    return {
        "species": species["name"],           
        "dex_no": species["dex_no"],           
        "types": list(species["types"]),      
        "level": level,                        
        "max_hp": max_hp,
        "current_hp": max_hp,
        "moves": ["Tackle"],                   
        "status": None,
        "species_ref": species,       
        "damage_range": [3, 7]         
    }
        
def choose_starter_pokemon(player, rival):
    print(f"Welcome {player.name}!")
    print("There are 3 starter Pokemon for you to choose from:")
    print("Bulbasaur, Charmander, and Squirtle")
    starter_choice = input("Enter the number of the Pokemon you choose: ")
    if starter_choice == "1":
        player_mon = pokedex.kanto_pokemon[0]
        player_mon = build_starter(player_mon)
        player.party.append(player_mon)
        rival_mon = pokedex.kanto_pokemon[3]
        rival_mon = build_starter(rival_mon)
        rival.party.append(rival_mon)
        print(f"You have chosen {player_mon['species']} and Rival Gary has chosen {rival_mon['species']}!")
        if debug:
            print(f"Your party is: {player.party}")
            print(f"Rival Gary's party is: {rival.party}")
            return player, rival, starter_choice            
        else:
            return player, rival, starter_choice
    elif starter_choice == "2":
        player_mon = pokedex.kanto_pokemon[3]
        player_mon = build_starter(player_mon)
        player.party.append(player_mon)
        rival_mon = pokedex.kanto_pokemon[6]
        rival_mon = build_starter(rival_mon)
        rival.party.append(rival_mon)
        print(f"You have chosen {player_mon['species']} and Rival Gary has chosen {rival_mon['species']}!")
        return player, rival, starter_choice
    elif starter_choice == "3":
        player_mon = pokedex.kanto_pokemon[6]
        player_mon = build_starter(player_mon)
        player.party.append(player_mon)
        rival_mon = pokedex.kanto_pokemon[0]
        rival_mon = build_starter(rival_mon)
        rival.party.append(rival_mon)
        print(f"You have chosen {player_mon['species']} and Rival Gary has chosen {rival_mon['species']}!")
        return player, rival, starter_choice
    else:
        print("Invalid input")
        choose_starter_pokemon(player, rival)

def battle(player, rival):
    foe = rival
    print(f"Rival {foe.name} has challenged you to a battle!")
    input("Press Enter to start the battle...")
    print(f"{player.name}: 'Let's go! {player.party[0]['species']}!'")
    input("Continue...")
    print(f"{foe.name}: 'I choose {foe.party[0]['species']}!'")
    enter_to_continue()
    turn = player
    while True:
        if turn == player:
            print("Your turn! Choose an action:")
            print("1. Attack")
            print("2. Item")
            print("3. Run")
            action = input("1: Attack, 2: Item, 3: Run: ")
            if action == "1":
                attack_choice = input(f"Choose an attack(1,2,3,4): {player.party[0]['moves']}")
                if attack_choice == "1":
                    attack = player.party[0]['moves'][0]
                    print(f"{player.party[0]['species']} use {attack}!")
                    damage = random.randint(player.party[0]['damage_range'][0], player.party[0]['damage_range'][1])
                    print(f"{player.party[0]['species']} did {damage} damage!")
                    foe.party[0]['current_hp'] -= damage
                    print(f"{foe.party[0]['species']} has {foe.party[0]['current_hp']} HP left!")
                    if foe.party[0]['current_hp'] <= 0:
                        print(f"{foe.party[0]['species']} fainted!")
                        print(f"{player.name} wins the battle!")
                        return
                    else:
                        turn = rival
                        continue
                else:
                    print("Invalid attack")
                    continue
            elif action == "2":
                print("You have no items")
                continue
            elif action == "3":
                print("You can't run away from a trainer battle!")
                return
            else:
                print("Invalid action")
                continue
        elif turn == rival:
            print(f"{foe.name}'s turn!")
            action = random.choice(["Attack", "Item"])
            if action == "Attack":
                attack = foe.party[0]['moves'][0]
                print(f"{foe.party[0]['species']} use {attack}!")
                damage = random.randint(foe.party[0]['damage_range'][0], foe.party[0]['damage_range'][1])
                print(f"{player.name}: 'Ouch! {damage} damage!'")
                player.party[0]['current_hp'] -= damage
                print(f"{player.party[0]['species']} has {player.party[0]['current_hp']} HP left!")
                if player.party[0]['current_hp'] <= 0:
                    print(f"{player.party[0]['species']} fainted!")
                    print(f"{foe.name} wins the battle!")
                    return
                else:
                    turn = player
                    continue
            elif action == "Item":
                print("Rival Gary Has no items")
                continue
            else:
                print("Invalid action")
                continue

def start_game():
    name = input("Enter your name: ")
    player = Player(name)
    rival = Rival()
    choose_starter_pokemon(player, rival)
    return player, rival


def main_menu():
    print("=" * 40)
    print("  Pokemon CLI Version")
    print("=" * 40)
    print("Enter...")

    while True:
        user_input = input("Press Enter to Play: ")
        if user_input == "":
            break
        else:
            print("Invalid input")
            continue

def game_loop():
    main_menu()
    player, rival = start_game()
    battle(player, rival)

game_loop()



    