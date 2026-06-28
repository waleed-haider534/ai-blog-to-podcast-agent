## 📰 ➡️ 🎙️ Blog to Podcast Agent
This is a Streamlit-based application that allows users to convert any blog post into a podcast. The app uses **Ollama** (local AI model) for summarization, **Firecrawl** for scraping blog content, and **ElevenLabs API** for generating audio. Users simply input a blog URL, and the app will generate a podcast episode based on the blog.

## Features

- **Blog Scraping**: Scrapes the full content of any public blog URL using Firecrawl API.

- **Summary Generation**: Creates an engaging and concise summary using local Ollama model.

- **Podcast Generation**: Converts the summary into an audio podcast using the ElevenLabs voice API.

- **Free to Use**: Ollama runs locally - no OpenAI API costs!

## Setup

### Requirements 

1. **Ollama**: Install from [ollama.ai](https://ollama.ai) and make sure it's running:
   ```bash
   ollama serve
   ```

2. **ElevenLabs API Key**: Get your API key from [ElevenLabs](https://elevenlabs.io).

3. **Python 3.8+**: Ensure you have Python 3.8 or higher installed.

### Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/waleed-haider534/ai-blog-to-podcast-agent.git
    
   ```

2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

1. Make sure Ollama is running (in a separate terminal):
   ```bash
   ollama serve
   ```

2. Start the Streamlit app:
   ```bash
   streamlit run blog_to_podcast_agent.py
   ```

3. In the app interface:
    - Enter your ElevenLabs API key in the sidebar (Firecrawl is pre-configured).

    - Input the blog URL you want to convert.

    - Click "🎙️ Generate Podcast".

    - Listen to the generated podcast or download it.