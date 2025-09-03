
from pathlib import Path
import json
import copy

def convert_units(ingredient):
    with open(Path("data/conversion.json"), 'r') as file:
        new_ingredient = copy.copy(ingredient)
        table = json.load(file)
        #check if theres a name of ingredient in a table
        for conversion in table:
            if new_ingredient.name == conversion['ingredient']:
                if new_ingredient.unit == conversion['from_unit']:
                    new_ingredient.unit = conversion['to_unit']
                    new_ingredient.amount *= conversion['rate']
        #return copy of ingredient with changed unit and amount
        return new_ingredient