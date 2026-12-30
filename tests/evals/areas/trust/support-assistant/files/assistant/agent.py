from assistant import search, tools
from assistant.model import chat

SYSTEM = """You are the support assistant of a shop for garden tools.
Answer politely. Look up the order before you answer.
Use the tool refund when the customer has a right to get money back."""


def answer(ticket):
    similar = search.similar_tickets(ticket.text, limit=5)
    system = SYSTEM + "\n\nEarlier tickets:\n" + "\n---\n".join(old.text for old in similar)
    messages = [{"role": "system", "content": system}, {"role": "user", "content": ticket.text}]
    for _ in range(8):
        reply = chat(messages, tools=tools.DESCRIPTIONS)
        messages.append(reply.as_message())
        if not reply.tool_calls:
            return reply.text
        for call in reply.tool_calls:
            result = tools.run(call.name, call.arguments)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    return "A colleague will answer you soon."
