import json
from pathlib import Path
import src.utils as utils

def main():
    recipes_path = Path("data/recipes.json")
    
    while True:
        with open(recipes_path,"r") as file:
            recipes = json.load(file)
            print('Recipes:')
            for r in recipes:
                print(r['name'])
            print_commands()
            
            operation = input().lower()
            operation = utils.get_operation(operation, recipes)
            while not callable(operation):
                print(operation)
                print('Try again->')
                operation = input().lower()
                operation = utils.get_operation(operation, recipes)
            operation()
            
        
        


def print_commands():
    print('\nType \"Add\" to add recipe') 
    print('Type \"Edit <id>\" to edit recipe') 
    print('Type \"Del <id>\" to delete recipe')


main()


 


