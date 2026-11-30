from anthropic import Anthropic
from dotenv import load_dotenv
 
load_dotenv()                      # .env -> vides mainīgie
client = Anthropic()               # atslēga no ANTHROPIC_API_KEY
 
atbilde = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=2000,
    system="Tu esi pacietīgs pasniedzējs. Atbildi latviski.",
    messages=[{"role": "user", "content": "Kas ir AI aģents?"}],
)
# atbildē var būt vairāki bloki (piem., "domāšana"), ņemam tikai teksta blokus
for bloks in atbilde.content:
    if bloks.type == "text":
        print(bloks.text)
print(atbilde.usage.input_tokens, atbilde.usage.output_tokens)
print(atbilde.stop_reason)         # "end_turn"