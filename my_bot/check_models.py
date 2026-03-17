import google.generativeai as genai

genai.configure(api_key="AIzaSyDU_qwjiKtlZfbw5Jerj4sE7CiAnvSFfSY")

for model in genai.list_models():
    print(model.name)