import streamlit as st
import random
import time
import dspy

# DSPy signature
class WriteFeedback(dspy.Signature):
    """
    Give some lively, actionable, supportive feedback to a GCSE English student trying to improve the structure of the paragraph they have written.
    """

    paragraph: str = dspy.InputField(desc="The student's work.")
    feedback: str = dspy.OutputField(desc="Generated feedback")

@st.cache_resource
def setup_dspy():
    feedback_llm = dspy.LM("ollama_chat/llama3.2:3b",
        api_base='http://localhost:11434',
        api_key='',
        temperature=0.01,
        track_usage=True,)

    dspy.configure(lm=feedback_llm)
    return feedback_llm

llm_setup = setup_dspy()

write_feedback = dspy.ChainOfThought(WriteFeedback)

json_path = "../data/optimized_write_feedback.json"

write_feedback.load(json_path)

prompts = [
    "Write a paragraph about the benefits of volunteering.",
    "Write a paragraph about the importance of school uniforms",
    "Write a paragraph about how phones are impacting our social relationships",
    "Write a paragraph about how AI is changing education.",
    "Write a paragraph about the importance of recycling."
]

st.session_state.setdefault("reveal_button_isDisabled", False)
st.session_state.setdefault("response_textarea_isDisabled", True)
st.session_state.setdefault("reveal_prompt", False)
st.session_state.setdefault("processing", False)
st.session_state.setdefault("stream_ready", False)
st.session_state.setdefault("submit_isDisabled", True)
st.session_state.setdefault("start_over", False)
st.session_state.setdefault('user_response', " ")

def reset_state():
    """Resets all relevant states for a fresh start."""
    st.session_state["reveal_button_isDisabled"] = False
    st.session_state["response_textarea_isDisabled"] = True
    st.session_state["reveal_prompt"] = False
    st.session_state["timer_running"] = False
    st.session_state["timer_finished"] = False
    st.session_state["start_over"] = False
    st.session_state["submit_isDisabled"] = True
    st.session_state["stream_ready"] = False
    st.session_state["processing"] = False
    st.session_state["user_response"] = " "

def reveal():
    """Start the task."""
    prompt = random.choice(prompts)
    st.session_state["prompt"] = prompt
    st.session_state["reveal_prompt"] = True
    st.session_state["reveal_button_isDisabled"] = True
    st.session_state["response_textarea_isDisabled"] = False
    st.session_state["submit_isDisabled"] = False

def process_response():
    if st.session_state['user_response'].strip():
        st.session_state['processing'] = True
        st.session_state["response_textarea_isDisabled"] = True
        st.session_state["submit_isDisabled"] = True
    else:
        return

def stream_data():
    st.session_state['processing'] = False
    for word in st.session_state['llm_response'].split(" "):
        yield word + " "
        time.sleep(0.13)

# --- App Layout ---
st.title("Feedback Generator")
st.write("Try out the feedback generator.")
st.write("This model is aimed at supporting GCSE English students to improve their writing.")
st.write("""
         Get some feedback for yourself:
         1. Click _reveal prompt_ to see the task.
         2. Write a little paragraph in response to the prompt.
         3. Click _submit_ to see your feedback.""")

st.button("Reveal prompt", on_click=reveal, disabled=st.session_state["reveal_button_isDisabled"])

if st.session_state['reveal_prompt']:
    st.info(f"**Prompt:** {st.session_state.get('prompt')}")
else:
    st.info("The prompt will appear here.")

paragraph = st.text_area(
    "Your response:",
    disabled=st.session_state["response_textarea_isDisabled"],
    key="user_response",
    height=250,
)
submit_button = st.button("Submit", on_click=process_response, type="tertiary", disabled=st.session_state['submit_isDisabled'])

# Processing logic with spinner
if st.session_state["processing"]:
    with st.spinner("Generating feedback..."):
        prediction = write_feedback(paragraph=st.session_state['user_response'])
        st.session_state['llm_response'] = prediction.feedback

    st.session_state['processing'] = False
    st.session_state['stream_ready'] = True
    st.rerun()

# Stream feedback
if st.session_state["stream_ready"]:
    st.write("Feedback:")
    st.write_stream(stream_data)
    st.session_state['start_over'] = True

if st.session_state['start_over']:
    st.button("Start again...", on_click=reset_state)