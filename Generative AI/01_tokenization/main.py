import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey there! My name is Nehan Pathan"

tokens = enc.encode(text)

print(f"Text: {text}")
print(f"Tokens: {tokens}")
print(f"Number of tokens: {len(tokens)}")

enc.decode([25216, 1354, 0, 3673, 1308, 382, 4475, 9737, 14027, 270])
print("Decoded text:", enc.decode(tokens))
