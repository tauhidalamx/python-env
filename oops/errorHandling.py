file = open('youtube.txt', 'w')

try:
    file.write('chai aur code')
finally:
    file.close()
with open('youtube.txt', 'r') as file:
    file.write('chai aur python') 