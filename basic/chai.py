from hello_world import chai
chai("green tea")
import math
print(math.sqrt(25))
import random
random_number = random.randint(1, 100)  
print(random_number)
chai = 'Masaala chai aur mera budy'
for letter in chai:
    print(letter)
tea = ['green tea', 'black tea', 'white tea']
print(tea[-1])
print(tea[1:3])
chai_types = {'massala': 'spicy', 'ginger': 'warm'}
for chai in chai_types:
    print(chai, chai_types[chai])
    for key, value in chai_types.items():
        print(key, value)

if "massala" in chai_types:
    print("Massala chai is available.")
    del chai_types["massala"]
    print(chai_types)