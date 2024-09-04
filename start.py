#import openai
from functools import reduce


#openai.api_key = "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"
initialPrompt = """Hace de cuenta que sos un analizador de sentimientos. Yo te paso sentimientos y vos analizas
                   el sentimiento de los mensajes y me das una respuesta con al menos 1 caracter y un máximo de 4 caracteres
                   SOLO RESPUESTAS NUMÉRICAS, -1 es negatividad máxima, 0 es neutral y 1 es positivo. (podes usar valores flotantes)."""
messages = [
    {"role": "system", "content": initialPrompt}
]

class Sentimental:
    def __init__(self):
        self.feelings = [
            "\x1b[1;31m"+'muy negativo'+"\x1b[0;37m",
            "\x1b[1;31m"+'negativo'+"\x1b[0;37m",
            "\x1b[1;31m"+'algo negativo'+"\x1b[0;37m",
            "\x1b[1;33m"+'neutral'+"\x1b[0;37m",
            "\x1b[1;33m"+'algo positivo'+"\x1b[0;37m",
            "\x1b[1;32m"+'positivo'+"\x1b[0;37m",
            "\x1b[1;32m"+'muy positivo'+"\x1b[0;37m",
            "\x1b[1;32m"+'muy muy positivo'+"\x1b[0;37m"
        ]
        self.ranges = [ -.6, -.3, 0, .3, .6, .9, 1 ]
    def analizar(self, feel_num):
        result = self.feelings[0]
        for i in range(len(self.ranges)):
            if feel_num >= self.ranges[i]:
                result = self.feelings[(i+1)]
            else:
                break

        return result


class AnalizadorDeSentimientos:
    def analizar_sentimiento(self, polaridad):
        if polaridad > -0.6 and polaridad <= -0.3:
            return "\x1b[1;31m"+'negativo'+"\x1b[0;37m"
        elif polaridad > -0.3 and polaridad < 0:
            return "\x1b[1;31m"+'algo negativo'+"\x1b[0;37m"
        elif polaridad == 0:
            return "\x1b[1;33m"+'neutral'+"\x1b[0;37m"
        elif polaridad > 0 and polaridad <= 0.3:
            return "\x1b[1;33m"+'algo positivo'
        elif polaridad > 0.3 and polaridad <= 0.6:
            return "\x1b[1;32m"+'positivo'
        elif polaridad > 0.6 and polaridad <= 0.9:
            return "\x1b[1;32m"+'muy positivo'
        elif polaridad > 0.9 and polaridad <= 1:
            return "\x1b[1;32m"+'muy muy positivo'
        else :
            return "\x1b[1;31m"+'muy negativo'+"\x1b[0;37m"


analizador = Sentimental()
analizador2 = AnalizadorDeSentimientos()

print("MY VERSION: ")

[print("RESULT: " + analizador.analizar(x)) for x in [-.7, -.5, -.2, .1, .3, .5, .7, .9, 1]]

print("\n\nHIS VERSION: ")

[print(analizador2.analizar_sentimiento(x)) for x in [-.7, -.5, -.2, .1, .3, .5, .7, .9, 1]]


#while True:
    
    #userPrompt = input("\x1b[1;33m"+"\nDecime algo: "+"\x1b[0;37m")
    #messages.append({"role": "user", "content": userPrompt})
    
    #completion = openai.ChatCompletion.create(
    #    model="gpt-3.5-turbo",
    #    messages=messages,
    #    max_tokens=1200
    #)

    # Agregar respuesta del modelo a la conver 
    #messages.append({
    #    "role": "assistant",
    #    "content": completion.choices[0].message['content']
    #})
    
    #sentimiento = analizador.analizar_sentimiento(float(completion.choices[0].message['content']))

    #print(sentimiento)

    
