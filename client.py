from google import genai

client = genai.Client(api_key="AIzaSyDye0M6DgXoFEg2iQiEbxBW470R3hlhOQ8")

response = client.models.generate_content(
    model="gemini-2.0-flash", contents="Explain how AI works in a few words"
)
print(response.text)