import streamlit as st

from dotenv import load_dotenv
from langchain.agents import create_agent
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
#from langchain_core.output_parsers import PydanticOutputParser
#from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool


load_dotenv()
tools=[search_tool, wiki_tool]
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]



#set up an llm 
@st.cache_resource
def build_research_agent():
    # Initialize Groq LLM
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        temperature=0
    )
    
    #setting up promt
    agent= create_agent(
    model=llm,
    tools=tools,
    system_prompt=(
    "You are a research assistant that generates research summaries. "
    "You MUST follow this process, in order:\n"
    "1. FIRST For questions about recent/latest/2026 developments, you MUST use search_tool and base the answer on it. "
"Use wiki_tool ONLY for established background definitions, never as the source for recent events."
    "2. WAIT for the tool results.\n"
    "3. ONLY THEN produce your final ResearchResponse, based on those results.\n"
    "Never produce the final ResearchResponse before calling at least one search tool. "
    "In 'sources', include only real and complete URLs or titles from the tool results — never invent them or provide the base URL of a site only! "
    "Only cite a source in 'sources' if you actually used information FROM it in your summary."
    "Do not cite a page just because it appeared in tool results."
    "Prefer claims supported by multiple independent sources; flag anything found in only one place."
    "In 'tools_used', list only tools you actually called."
    """Your summary must report SPECIFIC, recent findings from search_tool results — concrete techniques, 
tools, papers, or announcements with names and dates. Do not give generic background descriptions."""
),
    response_format=ResearchResponse
)

    return agent


#build the agent by calling func
agent = build_research_agent()

#page heading
st.title ("Your Personal Research Assistant")
st.caption("Ask a question and I will provide a research summary with sources.")


#making the convo memory 
if "messages" not in st.session_state:
    st.session_state.messages = []
    
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"]=="assistant" and msg.get("sources"):
            with st.expander(f"Sources ({len(msg['sources'])})"):
                for source in msg["sources"]:
                    st.markdown(f"- {source}")
                    
                    
if query:=st.chat_input("Enter your research query..... "):
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)
        
    with st.chat_message("assistant"):
        with st.spinner("Researching..."):
            history = [{"role": m["role"], "content": m["content"]}
                       for m in st.session_state.messages]
            try:
                raw = agent.invoke({"messages": history})
                result = raw["structured_response"]
                answer_text = result.summary
                sources = result.sources
                tools_used = result.tools_used
            except Exception as e:
                answer_text = f"Something went wrong: {e}"
                sources, tools_used = [], []
 
        st.markdown(answer_text)
        if sources:
            with st.expander(f"Sources ({len(sources)})"):
                for s in sources:
                    st.markdown(f"- {s}")
        if tools_used:
            st.caption(f"Tools used: {', '.join(tools_used)}")
 
    # store the assistant turn so it persists across the next rerun
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer_text,
        "sources": sources,
    })
 
# print("\n\n========== FULL TRACE ==========")
# for m in raw_response["messages"]:
#     m.pretty_print()
# print("\n\n========== END TRACE ==========\n")

# result = raw_response["structured_response"]
# print(result)
# print(result.summary)
# chain = prompt | llm | parser
# result = chain.invoke({})

# print(result)