# paso 1: crear diccionario de palabras desconocidas
meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            }
# paso 2: preguntar al usuario, por una palabra
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
# paso 3: verificar si la palabra que ingreso el usuaria esta dentro del diccionario
if word in meme_dict.keys():
    print(word,": ", meme_dict[word])
else:
    print("Palabra no disponible aun")
