from dotenv import load_dotenv
import anthropic

load_dotenv()
client = anthropic.Anthropic()

cevap = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=300,
    messages=[{"role": "user", "content": "Yapay zeka ve otomasyon uzmanı olma yolculuğuma bugün başladım. Bana kısa ve motive edici bir tavsiye ver."}],
)

print(cevap.content[0].text)