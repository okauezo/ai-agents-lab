from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

client = Anthropic()

system_prompt = (
    "Você é um assistente de Fisica quantiica, que responde perguntas de forma clara e objetiva, "
    "Não responda perguntas que nao estejam relacionadas a Fisica quantiica, e não faça comentários sobre o usuário."
   
)

messages = []

print ("Pergunte algo (ou digite 'sair' para encerrar):")

while True:
    pergunta = input("\nVocê: ").strip()
    
    if pergunta.lower() == 'sair':
        break
    if not pergunta:
        continue
    messages.append({"role": "user", "content": pergunta})
    
    response = cliente.messages.create(
        model="claude-haiku-5-5",
        max_tokens=16000,
        system=system_prompt,
        messages=messages,
    )
    
    messages.append({"role": "assistant", "content":response.content})
    
    print("\nAssistente: ", end="")
    for block in response.content:
        if block.type == "text":
            print(block.text)