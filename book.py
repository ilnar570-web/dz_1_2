from encodings import utf_8


def read_cook_book(recipes):
    cook_book={}
    with open("recipes.txt", "r", encoding="utf-8") as file:
 
        line =file.readlines()
        
        
        i=0
        while i < len(line):
            dish_name=line[i].strip()
            i+=1
        
            ingr_count=int(line[i].strip())
        
            i+=1
            ingredients=[]
            for k in range (ingr_count):
                a=line[i+k].split('|')
            
                ingredient_name=a[0]
                quantity=a[1]
                measure=a[2]
                
                ingredients.append({
                    'ingredient_name': ingredient_name, 
                    'quantity': int(quantity), 
                    'measure': measure.strip() 
                    })
            
            i+=1
            i+=ingr_count
            
            cook_book[dish_name]=ingredients
            
    return cook_book

cook_book=read_cook_book('recipes.txt')

with open("dictionary.txt", "w", encoding= "utf_8") as f:
     f.write('cook_book = {\n')
     for dish,ingredients in cook_book.items():
         f.write(f"'{dish}': [\n")
         for ingredient in ingredients:
             f.write(f'{ingredient} \n')
         f.write("],\n }")     

def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}

    for dish in dishes:
        if dish in cook_book:
            for ingredient in cook_book[dish]:
                name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']

                if name in shop_list:
                    shop_list[name]['quantity'] += quantity
                else:
                    shop_list[name] = {
                        'measure': measure,
                        'quantity': quantity
                    }

    return shop_list



result = get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2)


with open('dictionary_2.txt', 'w', encoding='utf-8') as f:
    f.write("{\n")
    for ingredient, details in result.items():
        f.write(f"  '{ingredient}': {{'measure': '{details['measure']}', 'quantity': {details['quantity']}}},\n")
    f.write("}\n")