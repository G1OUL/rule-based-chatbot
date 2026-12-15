# Orbit

A conversational assistant for your browser and terminal. Ask a question, follow up, or try a thought experiment like “What if Earth had two moons?” Orbit passes up to six previous exchanges along with your next message. New chat clears that context.

## Browser demo

[Open Orbit on GitHub Pages](https://g1oul.github.io/rule-based-chatbot/). The hosted page and a directly opened index.html use browser mode. News topics go to Hacker News via Algolia. Stories are ordered by submission time. Weather and city time use Open-Meteo. These lookups need internet access. For general AI questions, start the local server below and use **Open local AI chat** on the same computer.

## Run locally

Use Python 3.10 or newer. No pip packages are required. Install [Ollama](https://ollama.com/download), start it, and run these commands in the repository folder.

```sh
ollama pull qwen2.5-coder:7b
python main.py
```

On Windows you can use `py main.py`. Open [Orbit](http://127.0.0.1:8765) in your browser. Use Enter to send, Shift+Enter for a newline. The first response may take a while as Ollama loads the model. Set `OLLAMA_MODEL` to use a different installed chat model.

Local AI answers from model knowledge. The following English prompts use external data services even without an API key.

- “Weather in Mumbai” retrieves current conditions from [Open-Meteo](https://open-meteo.com/). Check the returned location and observation time.
- “What time is it in Tokyo?” uses Open-Meteo's timezone offset and your computer clock.
- “Latest news about science” retrieves dated headlines and links from Google News (English, India edition). Select **News** to search any topic for one message.

City lookups send the place name and coordinates to Open-Meteo. News searches send the search terms to Google News. Other local prompts go to Ollama on this computer. The local model cannot independently browse the web. It may give outdated or incorrect answers.

## General web search

For broader searches, start the server with an [OpenAI API key](https://platform.openai.com/api-keys) in the environment. This mode replaces Ollama. API usage and searches may incur charges. In PowerShell you can enter the key at a hidden prompt.

```powershell
$env:OPENAI_API_KEY = (Get-Credential -UserName API -Message 'Enter the API key as the password').GetNetworkCredential().Password
py main.py
```

Restart with the variable unset to return to local mode. Keep keys out of Git and browser code. Cloud mode sends your question and recent context to OpenAI with storage disabled in the Responses request. The model can search automatically. Select **Search web** to require a search for the next message. Source links appear below answers when provided. Verify important information against the linked sources.

The default cloud model is `gpt-6.2-sol`. Set `OPENAI_MODEL` to another [web-search capable model](https://developers.openai.com/api/docs/guides/tools-web-search) if needed.

## Terminal chat

Run `python main.py --cli` for terminal chat. Use `/search topic` to request news or cloud web search, `/new` to reset, and `exit` to quit.

## Testing

Run `python -m unittest -v` for offline tests.

## Hosting

The server listens on loopback only. Use `--port 9000` to change ports. Opening index.html directly or publishing only the HTML on GitHub Pages cannot run the Python backend. This development server is for personal use. Public hosting requires a production server, access controls and usage limits.
