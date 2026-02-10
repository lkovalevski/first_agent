# 🤖 Simple Python File Agent

A lightweight implementation of a **ReAct Agent** (Reasoning and Acting) built with Python and LiteLLM. 

## Project structure

first_agent/
├── main.py          # The Agent Loop
├── tools.py         # File system functions
├── requirements.txt # Dependencies
└── README.md        # Documentation

## 🌟 Features
- **Recursive Search**: Automatically looks for files in current and parent directories if the path isn't provided.
- **Tool Use**: Demonstrates how an LLM can interact with a local file system via structured JSON actions.
- **Short-term Memory**: The agent remembers previous steps to complete complex tasks.

## 🛠️ Tools Included
- `list_files`: Inspects directory contents.
- `find_file`: Smart search across directory levels.
- `read_and_summarize`: Reads local files and generates insights.

## 🚀 Quick Start
1. Clone the repo.
2. Install dependencies: `pip install litellm openai`
3. Set your API Key: `export OPENAI_API_KEY='your_key_here'`
4. Run: `python main.py`