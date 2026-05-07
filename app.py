from langchain_ollama import ChatOllama
from langchain.messages import HumanMessage, AIMessage
from langchain_core.runnables.config import RunnableConfig

from agent.graph import graph

import chainlit as cl


@cl.on_message
async def on_message(message: cl.Message):

    config = {"configurable": {"thread_id": cl.context.session.id}}

    cb = cl.LangchainCallbackHandler()

    final_answer = cl.Message(content="")

    async for chunk, metadata in graph.astream(
        {"messages": [HumanMessage(content=message.content)]},
        stream_mode="messages",
        config=RunnableConfig(callbacks=[cb], **config),
    ):

        if (
            isinstance(chunk, AIMessage)
            and chunk.content
            and not chunk.tool_calls
            and metadata["langgraph_node"] == "call_model"
        ):
            await final_answer.stream_token(chunk.content)

    await final_answer.send()
