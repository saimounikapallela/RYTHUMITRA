

import os
from dotenv import load_dotenv
from gnani.stt import GnaniSTTClient

load_dotenv()

api_key = os.getenv("GNANI_API_KEY")
client = GnaniSTTClient(api_key=api_key)

result = client.transcribe(
    "testfile.wav",
    language_code="te-IN"
)

print("Gnani transcription:")
print(result)