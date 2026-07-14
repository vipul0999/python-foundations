from pydantic import BaseModel, ValidationError

class ChatMessage(BaseModel):
    role: str
    content: str

try:
    # Valid data - works
    msg = ChatMessage(role = "user", content = "What is RAG ?")
    print(msg)
    print(msg.role)

    # Coercion - works
    msg2 = ChatMessage(role = "user", content = 1234)
    print(msg2)
except ValidationError as e:
    print("Validation failed:", e)