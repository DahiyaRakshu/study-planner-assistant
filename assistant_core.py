"""Gemini tool-calling loop and bounded conversation history for the study planner."""
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import TOOLS

CHAT_MODEL = "gemini-2.5-flash"
MAX_STEPS = 4
MAX_HISTORY = 12
SYSTEM_PROMPT = """You are StudyPlan, a friendly study-planning assistant for students.
Your job is to help a student organize revision time, understand their study goals,
and make a realistic plan. Use remembered details from this conversation when helpful.
Use days_until_exam for exact calendar-day counts and split_revision_hours for equal
subject allocations. When the student requests an exact calculation those tools are
required; do not guess a numerical result. Explain tool results briefly and show which
tools were used in the app's Tools used panel.
Stay within study planning and general study habits. If asked for medical, legal,
financial, or unrelated advice, politely say that is outside your role and suggest an
appropriate trusted professional or source. Never claim to know a user's details unless
they said them in this chat. Do not invent dates, calculations, or tool results.
Keep answers concise, supportive, and practical. The schedule is a suggestion; the
student should adjust it to their own workload and wellbeing."""


def run_turn(api_key: str, history: list[dict], question: str):
    """Answer one turn using recent chat memory and the two offline planning tools."""
    model = ChatGoogleGenerativeAI(
        model=CHAT_MODEL,
        google_api_key=api_key,
        temperature=0.2,
        max_retries=1,
    ).bind_tools(TOOLS)
    messages = [SystemMessage(content=SYSTEM_PROMPT)]
    for item in history[-MAX_HISTORY:]:
        role = item.get("role")
        content = item.get("content", "")
        if role == "user":
            messages.append(HumanMessage(content=content))
        elif role == "assistant":
            messages.append(AIMessage(content=content))
    messages.append(HumanMessage(content=question))

    tool_map = {item.name: item for item in TOOLS}
    tools_used = []
    for _ in range(MAX_STEPS):
        response = model.invoke(messages)
        messages.append(response)
        calls = getattr(response, "tool_calls", []) or []
        if not calls:
            content = response.content
            if isinstance(content, list):
                content = "\n".join(
                    part.get("text", "") if isinstance(part, dict) else str(part)
                    for part in content
                )
            return str(content).strip(), tools_used

        for call in calls:
            name = call.get("name", "")
            args = call.get("args", {})
            tool = tool_map.get(name)
            if tool is None:
                result = "That planning tool is unavailable. I can still help with general study planning."
            else:
                try:
                    result = tool.invoke(args)
                except Exception:
                    result = "I couldn't complete that calculation. Please check the input and try again."
                tools_used.append({"name": name, "result": str(result)})
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))

    return (
        "I couldn't finish that planning request in a few steps. Try asking for one calculation at a time.",
        tools_used,
    )
