from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
 from .world import DodoReMiWorld

songs_to_difficulties={
 '1812 Overture': [1, 2, 3, 4],
 'A B C D Little Star': [2, 3, 4],
 'Acceleringo': [2, 3, 4, 5],
 'Are We Not Birds?': [1, 2, 3, 4],
 'Bingo': [2, 3, 4, 5],
 'Bird Bossa': [2, 3, 4, 5],
 'Birdber Shop': [2, 3, 4],
 'Can Can': [3, 4, 5],
 "Champ'd Up": [3, 4, 5],
 'Chirptune': [1, 2, 3],
 'Civic Doodle': [2, 3, 4],
 'Dodo Re Mi': [2, 3, 4],
 'Fibbage 3': [2, 3, 4],
 'FixyText': [2, 3, 4],
 'Fur Elise': [2, 3, 4],
 'Habañera': [2, 3, 4],
 'Hypnotorious': [2, 3, 4],
 'In The Hall of the Mountain King': [2, 3, 4, 5],
 'Job Job': [2, 3, 4],
 'Maple Leaf Rag': [1, 2, 3, 4],
 'Moonlight Sonata': [2, 3, 4],
 'Nopus Opus': [1, 2, 3],
 'Pop Goes the Weasel': [1, 3, 4],
 'Quixort': [2, 3, 4],
 'Roomerang': [2, 3, 4],
 'Row, Row, Row, Your Boat': [1, 2, 3],
 'Serious Birdsness': [1, 2, 3],
 'Split The Room': [1, 2, 3, 4],
 'Tee K.O. 2': [2, 3, 4, 5],
 'The Devils and the Details': [2, 3, 4, 5],
 'The Flight of the Bumblebee': [2, 3, 4],
 'The Flower Duet': [2, 3, 4, 5],
 'The Wedding March': [2, 3, 4, 5],
 'The Wheel of Enormous Proportions': [2, 3, 4, 5],
 'Timejinx': [1, 2, 3, 4],
 'Tipsy Loon': [3, 4, 5],
 'Trivia Murder Party 2': [1, 3, 4],
 'Tutorial: Nature Is Cruel': [4],
 'Weapons Drawn': [2, 3, 4],
 "You Don't Know Jack: Full Stream": [2, 3, 4]}

#building ITEM_NAME_TO_ID. A more readable dict can be found in the .txt
songs = []
songdiff = []

# Used in the world.py
UNLOCK_REQUIREMENTS = {}

count = 1
for song, difficulties in songs_to_difficulties.items():
 if song != "Dodo Re Mi":
  all = {}
  for i in range(len(difficulties)):
   temp = {}
   temp[f"{song} - Difficulty {difficulties[i]} Unlock"] = count
   UNLOCK_REQUIREMENTS[f"{song} - Difficulty {difficulties[i]} Unlock"] = i + 1
   count += 1
   songdiff.append(temp)
   all.update(temp)
 songs.append(all)

ITEM_NAME_TO_ID = {}
for liste in songs:
 for item, value in liste.items():
  ITEM_NAME_TO_ID[item] = value


ITEM_NAME_TO_ID.update({"Dodo Re Mi Unlock" :293})
ITEM_NAME_TO_ID.update({"Bird": 292})

DEFAULT_ITEM_CLASSIFICATIONS={
song: ItemClassification.progression for song in ITEM_NAME_TO_ID.keys()
}
#adding fillers
fillers={
 "Bonus : It's Perfect Time !":286,
 "Bonus : Seems Easier ?":287,
 "Bonus : Win Easily !": 288,
 "Malus : You Lost Pathetically":289,
 "Malus : More Notes ??":290,
 "Malus : Seems Harder ?": 291
}

ITEM_NAME_TO_ID.update(fillers)

DEFAULT_ITEM_CLASSIFICATIONS.update({element:ItemClassification.filler for element in fillers.keys()})


class DodoReMiItem(Item):
 game="Dodo Re Mi"

def get_random_filler_item_name(world: DodoReMiWorld):
 if world.random.randint(0, 99) < world.options.trap_chance:
  return world.random.choice(["Malus : You Lost Pathetically", "Malus : More Notes ??", "Malus : Seems Harder ?"])
 return world.random.choice(["Malus : You Lost Pathetically","Malus : More Notes ??", "Malus : Seems Harder ?"])

def get_a_random_song(world:DodoReMiWorld) -> dict:
 """
 return all the necessary items to unlock a song with a random difficulty
 """
 return world.random.choice(songdiff)



def create_item_with_correct_classification(world:DodoReMiWorld,name:str):
 classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

 return DodoReMiItem(name,classification,ITEM_NAME_TO_ID[name],world.player)


def create_all_items(world:DodoReMiWorld):
 start=get_a_random_song(world)
 itempool = [
  world.create_item(name)
  for name in ITEM_NAME_TO_ID if name != "Bird" and name not in start and name != "Dodo Re Mi Unlock"
  for _ in range(world.unlock_requirements.get(name, 0))
 ]
 for _ in range(world.options.birds):
  itempool.append(world.create_item("Bird"))
 for name in start.keys():
  for _ in range(world.unlock_requirements[name]):
   world.push_precollected(world.create_item(name))

 #creating filler items -- to the end of this file
 number_of_items = len(itempool)
 needed_number_of_filler_items = len(world.multiworld.get_unfilled_locations(world.player))-number_of_items
 itempool+=[world.create_filler() for _ in range(needed_number_of_filler_items)]

 world.multiworld.itempool+=itempool


#nombre d'items plus important par difficultés(1 pour la plus basse,2,3,etc)
#achat de chansons avec des items de progression, plus cher pour chaque diff (-> out of logic)
#bonus : -de notes, toutes tes notes sont "perfect", baisser les points requis pour passer les niveaux bronze,gold,silver
#malus : +de notes, lose (points=0), monter les points requis pour la difficulté
