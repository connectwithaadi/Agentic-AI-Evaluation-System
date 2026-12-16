
from models import model
from tools import (
    calculate_right_refund,
    get_today_date,
    issue_refund_ticket,
    get_user_purchase_history
)

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage, SystemMessage
from prompts import agent_system_prompt
from objects import Answer
from langgraph.checkpoint.memory import InMemorySaver
from uuid import uuid4


load_dotenv()


# Main agent: Tool calling only
agent = create_agent(
    model=model,
    system_prompt=agent_system_prompt,
    tools=[
        calculate_right_refund,
        get_user_purchase_history,
        issue_refund_ticket,
        get_today_date
    ],
    checkpointer=InMemorySaver()
)


# Separate structured output function
def format_response(response_text: str) -> Answer:

    formatter_prompt = """
    You are a structured response formatter.

    Convert the agent's final response into the required Answer schema.

    Rules:
    1. answer: Preserve the agent's actual response.
    2. conversation: True if the agent needs more information
       from the user or is asking a follow-up question.
    3. conversation: False if the refund process is complete
       and no further user input is needed.

    Return valid JSON only.
    """

    result = model.with_structured_output(
        Answer,
        method="json_mode"
    ).invoke([
        SystemMessage(content=formatter_prompt),
        HumanMessage(content=response_text)
    ])

    return result


def run_conversation():

    config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    text = "I would like to request a refund"

    print(text)

    question = HumanMessage(content=text)

    conversation = True

    while conversation:

        # Execute agent and tools
        response = agent.invoke(
            {"messages": [question]},
            config=config
        )

        # Extract final agent response
        final_message = response["messages"][-1]

        response_text = final_message.text

        # Convert response into Answer object
        structured_response = format_response(response_text)

        print(structured_response.answer)

        conversation = structured_response.conversation

        if conversation:
            user_input = input("reply: \n")
            question = HumanMessage(content=user_input)

    print("The job is done!")


if __name__ == "__main__":
    run_conversation()
