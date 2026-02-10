import json
import os
from litellm import completion
from tools import list_files, find_file, read_and_summarize

# Configuration
MODEL = "openai/gpt-4o"

def generate_response(messages):
    response = completion(model=MODEL, messages=messages, max_tokens=1024)
    return response.choices[0].message.content

def parse_action(response):
    try:
        # Extract JSON from markdown blocks
        if "```json" in response:
            content = response.split("```json")[1].split("```")[0]
        elif "```" in response:
            content = response.split("```")[1].split("```")[0]
        else:
            content = response
        return json.loads(content.strip())
    except Exception as e:
        return {"tool_name": "error", "args": {"message": f"JSON Parse Error: {str(e)}"}}

# System Instructions
SYSTEM_PROMPT = """You are an expert File System Assistant.
FORMAT RULES:
1. Always respond with a JSON code block.
2. No conversational text before or after the JSON.
3. Schema: {"tool_name": "name", "args": {"key": "value"}}

AVAILABLE TOOLS:
- find_file: {"filename": "name.txt"}
- list_files: {"path": "C:\\path"}
- read_and_summarize: {"file_path": "full_path"}
- terminate: {"message": "closing text", "result": "final answer"}

IMPORTANT: 
When summarizing, you MUST include the FULL PATH of the file in the final result.
Use double backslashes (\\\\) for Windows paths.
"""

def run_agent(user_query):
    memory = []
    agent_rules = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ]
    
    iterations = 0
    max_iterations = 7

    while iterations < max_iterations:
        print(f"\n--- Iteration {iterations + 1} ---")
        response = generate_response(agent_rules + memory)
        action = parse_action(response)
        
        tool = action.get("tool_name")
        args = action.get("args", {})
        
        print(f"Action: {tool}")
        
        if tool == "list_files":
            output = list_files(args.get("path", "."))
        elif tool == "find_file":
            output = find_file(args.get("filename"))
        elif tool == "read_and_summarize":
            path = args.get("file_path")
            content = read_and_summarize(path)
            output = {"content": content, "path": path, "instruction": "Summarize this."}
        elif tool == "terminate":
            print(f"\nFINAL RESULT:\n{args.get('result')}")
            break
        else:
            output = {"error": f"Tool {tool} not found."}

        memory.extend([
            {"role": "assistant", "content": response},
            {"role": "user", "content": json.dumps(output)}
        ])
        iterations += 1

if __name__ == "__main__":
    query = "Can you find and summarize the file 'test.txt'?"
    run_agent(query)