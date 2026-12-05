import asyncio

from dotenv import load_dotenv
from google.adk.runners import InMemoryRunner
from google.genai import types

from agent import root_agent


load_dotenv()

APP_NAME = "llm_auditor"
USER_ID = "local_user"

STATEMENT = (
    "Double check this: Earth is further away from the Sun than Mars."
)


async def main():
    runner = InMemoryRunner(
        agent=root_agent,
        app_name=APP_NAME,
    )

    session = await runner.session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
    )

    message = types.Content(
        role="user",
        parts=[
            types.Part.from_text(text=STATEMENT)
        ],
    )

    try:
        async for event in runner.run_async(
            user_id=USER_ID,
            session_id=session.id,
            new_message=message,
        ):
            if event.content and event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        print(f"\n[{event.author}]")
                        print(part.text)

    finally:
        await runner.close()


if __name__ == "__main__":
    asyncio.run(main())