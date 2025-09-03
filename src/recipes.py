class Ingredient:
    def __init__(self):
        self.name = ''
        self.unit = ''
        self.amount = 0.0

    def __str__(self):
        return f'{self.amount} {self.unit} of {self.name}'
    
    def to_dict(self):
        return {'name': self.name, 'unit': self.unit, 'amount': self.amount}
    
        
    
class Recipe:
    def __init__(self):
        self.title = ''
        self.ingredients = []
        self.steps = ''
    
    def toJSON(self):
        return {"name": self.title, "ingredients": self.ingredients, "steps": self.steps}

