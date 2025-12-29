from pydantic import BaseModel, Field, ValidationError
from typing import List, Literal
from datetime import datetime

class LLMMessage(BaseModel):
    role: Literal["user", "assistant", "system"]
    content: str
    tokens: int = Field(ge=0)
    timestamp: datetime = Field(default_factory=datetime.now)

def format_messages(messages: List[LLMMessage]) -> str:
    if not messages:
        return "Empty"
    
    lines = []
    for m in messages:
        if not m.content.strip():
            return "Empty"
        lines.append(f"{m.timestamp.isoformat()} | {m.role} {m.tokens} : {m.content}")
    return "\n".join(lines)

def try_make(**kwargs):
    try:
        msg = LLMMessage(**kwargs)
        print("created: ", msg.model_dump())
        print(format_messages([msg]))
    except ValidationError as e:
        print("Validation Error!!")
        print(e)
        
print("[No.1]")
try_make(role="user", content="Hello", tokens=3, timestamp='2025-12-29')
print('#############################################################################')
print()

print("[No.2]")
try_make(role="user", content="   ", tokens=3)
print('#############################################################################')
print()

print("[No.3]")
try_make(role="usr", content="Hello", tokens=3)
print('#############################################################################')
print()

print("[No.4]")
try_make(role="user", content="Hello", tokens=-1)
print('#############################################################################')
print()

print("[No.5]")
try_make(role="user", tokens=3)
print('#############################################################################')
print()

print("[No.6]")
try_make(role="user", content="", tokens=3)
print('#############################################################################')
print()