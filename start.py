from openai import OpenAI


client = OpenAI(api_key = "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")
initialPrompt = """hace de cuenta que sos un analizador de sentimientos. yo te paso sentimientos y vos analizas el sentimiento de los mensaje y me das una respuesta con al menos 1 caracter y un máximo de 4 caracteres
SOLO RESPUESTAS NUMÉRICAS, -1 es negatividad máxima, 0 es neutral y 1 es positivo. (podes usar valores flotantes)."""
mensajes = [{"role": "system", "content": initialPrompt}]

class Sentimiento():
    def __init__(self,nombre,color):
        self.nombre = nombre
        self.color = color
    
    def __str__(self):
        return "\033[3{}mEste mensaje es: {}\033[0m".format(self.color, self.nombre)
    
class AnalizadorDeSentimientos():
    def __init__(self, rangos):
        self.rangos = rangos
    
    def analizar_sentimiento(self,polaridad):
        for rango, sentimiento in self.rangos:
            if rango[0] < polaridad <= rango[1]:
                return sentimiento
        return Sentimiento("muy negativo","1")

rangos = [
    ((-0.8,-0.4),Sentimiento("negativo","1")),
    ((-0.4,-0.1),Sentimiento("un poco negativo","1")),
    ((-0.1,0.1),Sentimiento("neutro","3")),
    ((0.1,0.4),Sentimiento("un poco positivo","2")),
    ((0.4,0.8),Sentimiento("positivo","2")),
    ((0.8,1),Sentimiento("muy positivo","2"))
]

analizador = AnalizadorDeSentimientos(rangos)

user_prompt = input("\033[33m" + "\nDime algo: " + "\033[0m")

while user_prompt!="dejame":
    mensajes.append({"role": "user", "content": user_prompt})
    
    completion = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = mensajes,
        max_tokens = 8
    )
    
    respuesta = completion.choices[0].message.content
    mensajes.append({"role": "assistant", "content": respuesta})
    
    sentimiento = analizador.analizar_sentimiento(float(respuesta))
    print(sentimiento)
    user_prompt = input("\033[33m" + "\nDime algo: " + "\033[0m")

    
