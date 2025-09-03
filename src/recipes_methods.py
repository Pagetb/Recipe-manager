import json
from pathlib import Path


recipes_path = Path(__file__).parent.parent / "data" / "recipes.json"
    
    
def add_recipe(get_recipe_func, recipes_list):
    with open(recipes_path,"w") as file:
        recipes = list(recipes_list)
        recipe = get_recipe_func()
        recipes.append(recipe.toJSON())
        json.dump(recipes,file, indent=4)
        
                 
         
def edit_recipe(id):
    #edit logic
    pass


def delete_recipe(id):
    #delete logic
    pass

