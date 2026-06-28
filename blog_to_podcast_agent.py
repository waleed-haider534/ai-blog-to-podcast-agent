import os
from dotenv import load_dotenv
import requests
from elevenlabs import ElevenLabs
import streamlit as st

# Streamlit Setup
st.set_page_config(page_title="📰 ➡️ 🎙️ Blog to Podcast", page_icon="🎙️")
st.title("📰 ➡️ 🎙️ Blog to Podcast Agent")

# Pre-configured API Keys
load_dotenv()
ELEVENLABS_KEY = os.getenv("ELEVENLABS_API_KEY")
FIRECRAWL_KEY = os.getenv("FIRECRAWL_API_KEY")
OLLAMA_BASE_URL = "http://localhost:11434"

# Blog URL Input
url = st.text_input("Enter Blog URL:", "")

# Generate Button
if st.button("🎙️ Generate Podcast", disabled=not url.strip()):
    if not url.strip():
        st.warning("Please enter a blog URL")
    else:
        with st.spinner("Scraping blog and generating podcast..."):
            try:
                # Step 1: Scrape the blog using Firecrawl API
                st.info("📥 Scraping blog content...")

                firecrawl_response = requests.post(
                    "https://api.firecrawl.dev/v1/scrape",
                    headers={
                        "Authorization": f"Bearer {FIRECRAWL_KEY}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "url": url,
                        "formats": ["markdown"]
                    }
                )

                if firecrawl_response.status_code != 200:
                    st.error(f"Firecrawl error: {firecrawl_response.text}")
                    st.stop()

                scraped_content = firecrawl_response.json().get("data", {}).get("markdown", "")

                if not scraped_content:
                    st.error("Failed to extract blog content")
                    st.stop()

                st.success("✅ Blog scraped!")

                # Step 2: Summarize using Ollama (local model)
                st.info("🤖 Summarizing content...")

                prompt = f"""You are a podcast host. Summarize the following blog content into a short,
engaging script (500-1000 characters) that someone would read aloud as a podcast.
Write in a conversational, friendly tone. Focus on the main points only.

Blog content:
{scraped_content[:5000]}"""

                ollama_response = requests.post(
                    f"{OLLAMA_BASE_URL}/api/generate",
                    json={
                        "model": "qwen2.5:1.5b",
                        "prompt": prompt,
                        "stream": False
                    }
                )

                if ollama_response.status_code != 200:
                    st.error(f"Ollama error: {ollama_response.text}")
                    st.stop()

                summary = ollama_response.json().get("response", "")

                if not summary:
                    st.error("Failed to generate summary")
                    st.stop()

                st.success("✅ Summary generated!")

                # Step 3: Generate audio using ElevenLabs
                st.info("🎙️ Generating podcast audio...")

                client = ElevenLabs(api_key=ELEVENLABS_KEY)

                audio_generator = client.text_to_speech.convert(
                    text=summary,
                    voice_id="JBFqnCBsd6RMkjVDRZzb",
                    model_id="eleven_multilingual_v2"
                )

                # Collect audio chunks
                audio_chunks = []
                for chunk in audio_generator:
                    if chunk:
                        audio_chunks.append(chunk)
                audio_bytes = b"".join(audio_chunks)

                # Display audio
                st.success("🎧 Podcast generated!")
                st.audio(audio_bytes, format="audio/mp3")

                # Download button
                st.download_button(
                    "📥 Download Podcast",
                    audio_bytes,
                    "podcast.mp3",
                    "audio/mp3"
                )

                # Show summary
                with st.expander("📄 Podcast Script"):
                    st.write(summary)

            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to Ollama. Make sure Ollama is running: `ollama serve`")
            except Exception as e:
                st.error(f"Error: {e}")