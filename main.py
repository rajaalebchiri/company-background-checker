import asyncio
from langchain.messages import HumanMessage
from langsmith import traceable
from agent.graph import graph
from langchain_core.utils.uuid import uuid7

@traceable
async def main():
    
    thread_id = str(uuid7())
    config = {"configurable": {"thread_id": thread_id}}

    async for chunk in graph.astream(
        {
            "messages": [
                HumanMessage(
                    content="we will start working with OpenAI and we need informations about them"
                )
            ]
        }, config=config
    ):
        for node, update in chunk.items():
            print("Update from node", node)
            update["messages"][-1].pretty_print()
            print("\n\n")


if __name__ == "__main__":
    asyncio.run(main())
