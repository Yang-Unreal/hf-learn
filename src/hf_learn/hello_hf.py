from transformers import pipeline

classifier = pipeline("sentiment-analysis")
res = classifier("I love learning AI with Hugging Face and uv!")
print(res)
