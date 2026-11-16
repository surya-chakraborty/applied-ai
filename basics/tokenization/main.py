import tiktoken

enc = tiktoken.encoding_for_model('gpt-4o')
message = "500 days of summer"
tokens = enc.encode(message)

print(tokens)

tokens = [40, 13007, 1608]
decoded = enc.decode(tokens)
print(decoded)