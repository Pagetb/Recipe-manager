#validation, output
from . import conversion, recipes_methods, recipes


def get_operation(operation, recipes_list):
    if operation == 'add':
        return lambda: recipes_methods.add_recipe(get_recipe, recipes_list)
    operation = operation.split(' ', maxsplit=1)
    if len(operation) == 2:
        if operation[0] == 'edit':
            if check_id(operation[1],recipes_list):
                return lambda: recipes_methods.edit_recipe(operation[1])
            else:
                return 'Invalid id'
        elif operation[0] == 'del':
            if check_id(operation[1],recipes_list):
                return lambda: recipes_methods.delete_recipe(operation[1])
            else:
                return 'Invalid id'
        else:
            return'Invalid input'
    else: 
        return 'Invalid input'


def check_id(id, recipes_list):
    if str(id).isspace():
        return False
    if not str(id).isdigit():
        return False
    index = int(id)-1
    if index < 0 or index >= len(list(recipes_list)):
        return False
    return True
  

def get_recipe():
    recipe = recipes.Recipe()
    
    recipe.title = get_title()
    recipe.ingredients = get_ingredients()
    recipe.steps = get_steps()
    
    return recipe
    
            

def get_title():
    print('Enter recipe title->')
    title = input()
    while not validate_title(title):
        print('Title is empty, try again->')
        title = input()
    return title


def get_ingredients():
    ingredients = []
    while True:
        ingredient = recipes.Ingredient()
        while True:
            print('Enter ingredient name->')
            name = input().strip()
            
            is_valid, error_message = validate_title(name)
            if is_valid:
                ingredient.name = name
                break
            
            print(error_message)
        
        while True:
            print('Enter unit->')
            unit = input().strip()
            
            is_valid, error_message = validate_unit(unit)
            if is_valid:
                ingredient.unit = unit
                break
            
        while True:
            print('Enter amount->')
            amount = input().strip()
            
            is_valid, error_message = validate_amount(amount)
            if is_valid:
                ingredient.amount = float(amount)
                break
            
            print(error_message)
        
        ingredients.append(conversion.convert_units(ingredient).to_dict())
        print(f'Ingredient "{ingredient}" succesfully added, if you want to end type y')
        descision = input().strip().lower()
        if descision == 'y':
            break
    return ingredients


def get_steps():
    print("Enter steps in a line separated by , ->\nExample: Crack the eggs, beat the eggs,put in a pan")
    steps = input().strip().split(',')
    is_valid, error_message = validate_steps(steps)
    if not is_valid:
        print(error_message)   
    return steps
   
    
def validate_title(title:str) -> tuple[bool, str]:
    if title.strip() == '':
        return False,'Title is empty!'
    if title.isdigit():
        return False,'Title should be a word or a sentence!'
    return True,''


def validate_amount(amount:str) -> tuple[bool, str]:
    if amount == '':
        return False, 'Amount is empty'
    try:
        amount = float(amount)
        if amount < 0:
            return False, 'Amount must be a positive number'
        return True, ''
    except ValueError:
        return False, 'Amount must be a number'

def validate_unit(unit:str) -> tuple[bool, str]:
    if unit.strip() == '':
        return False,'Unit is empty!'
    if unit.isdigit():
        return False,'Unit should be a single word'
    return True,''

def validate_steps(steps:list) -> tuple[bool,str]:
    if len(steps) == 0:
        return False, 'Recipe must have steps'
    for step in steps:
        if str(step).strip() == '':
            return False,f'Step {steps.index(step)+1} is empty!'
        if str(step).isdigit():
            return False,f'Step {steps.index(step)+1} should be a word or a sentence'
    return True, ''

