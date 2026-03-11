from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    input = "In one sentence, what is CS50?"
    model = "gpt-5"
)