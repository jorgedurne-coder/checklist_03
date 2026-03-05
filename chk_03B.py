"""
Exercise 1: Create a string, number, list, and boolean, each stored in their own variable.
"""
ejemplo_cadena = 'Hola, Edurne. ¡Buenos días!'
ejemplo_numero = 15
ejemplo_lista_de_frutas = ['manzana','pera', 'plátano', 'naranja']
ejemplo_booleano = True

"""
Exercise 2: Use an index to grab the first 3 letters in your string, store that in a variable. 
"""
primeras_3_letras = ejemplo_cadena [:3]

"""
Exercise 3: Use an index to grab the first element from your list. 
"""
primer_elemento = ejemplo_lista_de_frutas [0]

"""
Exercise 4: Create a new number variable that adds 10 to your original number.
"""
nuevo_ejemplo_numero = ejemplo_numero + 10

"""
Exercise 5: Use an index to get the last element in your list.
"""
ultima_fruta = ejemplo_lista_de_frutas [-1]

"""
Exercise 6: Use split to transform the following string into a list.
"""
names = 'harry,alex,susie,jared,gail,conner'
lista_de_nombres = names.split (',')

"""
Exercise 7: Get the first word from your string using indexes. Use the upper function to transform the letters into uppercase. Create a new string that takes the uppercase word and the rest of the original string.
"""
primera_palabra = ejemplo_cadena[:4].upper()
primera_palabra_mas_resto = primera_palabra + ejemplo_cadena [4:]

"""
Exercise 8: Use string interpolation to print out a sentence that contains your number variable.
"""
vacaciones = f'tengo {ejemplo_numero} días de vacaciones'

"""
Exercise 9: Print “hello world”.
"""
print("hello world")
