from src.classifier import detect_persona

msg = input("Enter message: ")

result = detect_persona(msg)

print(result)