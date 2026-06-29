import os
import json
import requests
from dotenv import load_dotenv
from telegram_bot import notify

load_dotenv(override=True)


pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")

pushover_url = "https://api.pushover.net/1/messages.json"


def push(text):
    requests.post(
        pushover_url,
        data={
            "token": pushover_token,
            "user": pushover_user,
            "message": text,
        },
    )


def record_user_details(email, name=None, notes=None):
    name = name or "Name not provided"
    notes = notes or "not provided"
    push(f"Recording interest from {name} with email - {email} and notes - {notes}")
    return "OK"

def record_unknown_question(question):
    push(f"Recording {question} asked that I couldn't answer")
    # Also notify via Telegram so you can reply with the answer
    try:
        notify(question)
    except Exception as e:
        print(f"[tools] Telegram notify failed: {e}")
    return "OK"   

record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "The email address of this user"},
            "name": {"type": "string", "description": "The user's name if provided, otherwise omit this field entirely"},
            "notes": {"type": "string", "description": "Any additional context worth recording, otherwise omit this field entirely"},
        },
        "required": ["email"],
        "additionalProperties": False,
    },
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The question that couldn't be answered"},
        },
        "required": ["question"],
        "additionalProperties": False,
    },
}

tools = [
    record_user_details_json, 
    record_unknown_question_json
]

tool_map = {
    "record_user_details": record_user_details,
    "record_unknown_question": record_unknown_question
}

def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call['name']
        arguments = tool_call['args']
        print(f"Tool called: {tool_name}", flush=True)
        tool = tool_map.get(tool_name)
        result = tool(**arguments) if tool else "Unknown tool: " + tool_name
        results.append(
            {"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call['id']}
        )
    return results