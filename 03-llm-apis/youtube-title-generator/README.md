# YouTube Title Generator

A Python application that generates YouTube video titles
and explanations using an LLM API.

## How It Works

- Reads system instructions and user prompts from text files.
- Sends an API request to a language model hosted on GroqCloud.
- Extracts the generated response.
- Saves the suggested titles into a text file.

## Technologies

- Python
- OpenAI Python SDK
- GroqCloud
- GPT-OSS 20B
- python-dotenv

## What I Learned

- LLM API integration
- API authentication and environment variables
- Inference providers
- System and user prompts
- Python file handling
- Response parsing

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Create a `.env` file containing your GROQ_API_KEY.
4. Run `python chatbot.py` from the project directory.

## Example Output

[View generated titles](responses/titles.txt)

## Reference

Adapted from [George Shakan's OpenAI API tutorial](https://github.com/georgeshakan/YouTube/tree/main/youtube-titles)
using GroqCloud and the Responses API.