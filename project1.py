# ============================================================
#   SiteGPT-Style Agent — Powered by Groq (Free & Fast)
# ============================================================
# SETUP (run these once in your terminal):
#   python -m pip install groq beautifulsoup4
#
# USAGE:
#   python sitegpt_agent.py
# ============================================================

import urllib.request
import ssl
from bs4 import BeautifulSoup
from groq import Groq

# ── 1. CONFIG ─────────────────────────────────────────────
GROQ_API_KEY = "YOUR_GROQ_API_KEY"
# Get free key at: https://console.groq.com

# ── 2. SCRAPE WEBSITE ─────────────────────────────────────
def scrape_website(url: str) -> str:
    """Fetches and cleans text content from a URL using urllib."""
    print(f"\n🌐 Scraping: {url}")
    try:
        # Use urllib instead of requests (more compatible with Windows)
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                "Accept-Language": "en-US,en;q=0.9",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
            }
        )

        # Bypass SSL issues on Windows
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE

        with urllib.request.urlopen(req, timeout=30, context=ctx) as response:
            html = response.read().decode("utf-8", errors="ignore")

        soup = BeautifulSoup(html, "html.parser")

        # Remove scripts, styles, nav clutter
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        text = soup.get_text(separator="\n", strip=True)
        text = text[:6000]
        print(f"✅ Scraped {len(text)} characters of content")
        return text

    except Exception as e:
        print(f"❌ Error scraping website: {e}")
        return ""

# ── 3. SETUP GROQ ─────────────────────────────────────────
def setup_groq():
    """Initializes Groq client."""
    client = Groq(api_key=GROQ_API_KEY)
    return client

# ── 4. ASK GROQ ───────────────────────────────────────────
def ask_question(client, website_content: str, question: str, chat_history: list) -> str:
    """Sends question + website context to Groq."""

    messages = [
        {
            "role": "system",
            "content": f"""You are a helpful assistant that answers questions ONLY based on the website content provided below.
If the answer is not found in the website content, say "I couldn't find that information on this website."
Keep answers short and clear.

--- WEBSITE CONTENT ---
{website_content}
-----------------------"""
        }
    ]

    for entry in chat_history:
        messages.append({"role": "user", "content": entry["question"]})
        messages.append({"role": "assistant", "content": entry["answer"]})

    messages.append({"role": "user", "content": question})

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        max_tokens=500,
        temperature=0.7
    )

    return response.choices[0].message.content

# ── 5. MAIN AGENT LOOP ────────────────────────────────────
def main():
    print("=" * 55)
    print("   🤖 SiteGPT Agent — Powered by Groq + LLaMA 3")
    print("=" * 55)

    url = input("\n🔗 Enter website URL (e.g. https://example.com): ").strip()
    if not url.startswith("http"):
        url = "https://" + url

    website_content = scrape_website(url)
    if not website_content:
        print("❌ Could not scrape website. Please check the URL.")
        return

    print("\n🔧 Setting up Groq...")
    client = setup_groq()
    print("✅ Ready! You can now ask questions about the website.\n")

    chat_history = []

    print("-" * 55)
    print("💬 Ask anything about the website. Type 'quit' to exit.")
    print("-" * 55)

    while True:
        question = input("\nYou: ").strip()

        if not question:
            continue
        if question.lower() in ["quit", "exit", "q"]:
            print("\n👋 Goodbye!")
            break

        print("\n🤔 Thinking...")

        try:
            answer = ask_question(client, website_content, question, chat_history)
            print(f"\n🤖 Agent: {answer}")
            chat_history.append({"question": question, "answer": answer})

        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("💡 Tip: Wait a moment and try again.")

if __name__ == "__main__":
    main()