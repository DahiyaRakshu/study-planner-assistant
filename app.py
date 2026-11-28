import streamlit as st

from assistant_core import run_turn

st.set_page_config(page_title="StudyPlan Assistant", page_icon="📚", layout="centered")
st.title("📚 StudyPlan Assistant")
st.caption("A study planner that remembers your goals and uses tools for exact date and time calculations.")
st.info("For study organization and general study habits only; this is not medical, legal, or financial advice.")

with st.sidebar:
    st.header("Your session")
    api_key = st.text_input(
        "Gemini API key",
        type="password",
        help="Used only to call Gemini for this session. This app does not save or print it.",
    )
    st.caption("Your chat memory lives in this browser session. It is not written to a file.")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    with st.expander("What this assistant can do"):
        st.markdown("- Remember your subjects and study goals during this chat\n- Count days until an exam\n- Divide revision hours evenly across subjects")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("tools"):
            with st.expander("Tools used"):
                for used in message["tools"]:
                    st.markdown(f"**{used['name']}**")
                    st.code(used["result"], language=None)

question = st.chat_input("Tell me what you're studying or ask for a plan")
if question:
    previous = st.session_state.messages.copy()
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        if not api_key.strip():
            answer = "Add your Gemini API key in the sidebar to start a planning conversation."
            tools_used = []
        else:
            with st.spinner("Planning with you…"):
                try:
                    answer, tools_used = run_turn(api_key.strip(), previous, question)
                except Exception:
                    answer = "I couldn't complete that turn. Check your key or quota, then try again."
                    tools_used = []
        st.markdown(answer)
        if tools_used:
            with st.expander("Tools used"):
                for used in tools_used:
                    st.markdown(f"**{used['name']}**")
                    st.code(used["result"], language=None)
    st.session_state.messages.append({
        "role": "assistant", "content": answer, "tools": tools_used
    })
