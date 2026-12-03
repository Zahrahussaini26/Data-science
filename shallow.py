original = {"name": "Amina", "score": 82}
copied = original.copy()

copied["score"] = 95
print(original)
print(copied)
print(original is copied)
