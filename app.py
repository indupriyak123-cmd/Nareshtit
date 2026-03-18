import streamlit as st
from langchain.agents import create_tool_calling_agent
from langchain_core.agents import AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.tools import DuckDuckGoSearch
# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="AI Tool Toggle", layout="centered")

st.title("🤖 AI Agent with Tool Toggle")
st.write("Turn Web Search ON/OFF from sidebar")

# ----------------------------
# SIDEBAR TOGGLE
# ----------------------------
with st.sidebar:
    st.header("⚙️ Settings")
    use_search = st.toggle("Enable Web Search", value=True)

# ----------------------------
# TOOLS
# ----------------------------
web_tool = DuckDuckGoSearchRun()

# Toggle logic
active_tools = [web_tool] if use_search else []

# ----------------------------
# LLM (Use your OpenAI key)
# ----------------------------
llm = ChatOpenAI(
    api_key="YOUR_OPENAI_API_KEY",
    temperature=0
)

# ----------------------------
# PROMPT
# ----------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant"),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

# ----------------------------
# AGENT
# ----------------------------
agent = create_tool_calling_agent(llm, active_tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=active_tools,
    verbose=True
)

# ----------------------------
# USER INPUT
# ----------------------------
user_input = st.text_input("Ask your question:")

if user_input:
    with st.spinner("Thinking..."):
        response = agent_executor.invoke({"input": user_input})
        st.write("### 🤖 Response:")
        st.write(response["output"])
