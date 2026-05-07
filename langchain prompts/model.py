from google import genai

client = genai.Client(api_key="AIzaSyApGr4c54mj-B7r24f0BmXeGdceo4JhwnU")

models = client.models.list()

for m in models:
    print(m.name)