from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from agent.llm import get_llm
from agent.tools import all_tools


def create_agent():
    """Create an agent with native tool calling (no ReAct)."""
    llm = get_llm()
    # Bind tools to the LLM so it knows what's available
    llm_with_tools = llm.bind_tools(all_tools)

    # Build a lookup dict: tool name -> tool function
    tool_map = {tool.name: tool for tool in all_tools}

    def run(task: str):
        """Run the agent loop: send message -> tool calls -> execute -> repeat."""
        messages = [HumanMessage(content=task)]

        while True:
            # Ask the LLM
            response = llm_with_tools.invoke(messages)
            messages.append(response)

            # If no tool calls, we're done
            if not response.tool_calls:
                yield {"type": "answer", "content": response.content}
                break

            # Show thinking if there's content alongside tool calls
            if response.content:
                yield {"type": "think", "content": response.content}

            # Execute each tool call
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                yield {"type": "tool_call", "name": tool_name, "args": tool_args}

                # Run the tool
                tool = tool_map.get(tool_name)
                if tool:
                    result = tool.invoke(tool_args)
                else:
                    result = f"Error: Unknown tool '{tool_name}'"

                yield {"type": "tool_result", "name": tool_name, "result": result}

                # Add tool result to messages so the LLM sees it
                messages.append(
                    ToolMessage(content=str(result), tool_call_id=tool_call["id"])
                )

    return run
