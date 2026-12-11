import streamlit as st

st.set_page_config(
    page_title="DocuMind - AI Document Chat",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for Premium SaaS Landing Page
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,500;0,600;1,500;1,600&display=swap');

/* --- Smooth Scrolling --- */
html {
    scroll-behavior: smooth;
}

/* Offset to prevent sections hiding behind sticky navbar */
.scroll-anchor {
    scroll-margin-top: 120px; 
}

/* --- Global Background System --- */
[data-testid="stAppViewContainer"] {
    background-color: #04060c;
    background-image: 
        radial-gradient(ellipse at 50% 50%, transparent 40%, rgba(2, 3, 6, 0.8) 100%),
        radial-gradient(ellipse at 50% -10%, rgba(14, 165, 233, 0.12) 0%, rgba(30, 58, 138, 0.06) 40%, transparent 70%),
        radial-gradient(ellipse at 50% 50%, rgba(139, 92, 246, 0.04) 0%, rgba(30, 58, 138, 0.02) 40%, transparent 60%),
        radial-gradient(ellipse at 50% 110%, rgba(14, 165, 233, 0.09) 0%, rgba(30, 58, 138, 0.05) 50%, transparent 80%),
        url('data:image/svg+xml;utf8,%3Csvg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"%3E%3Cfilter id="noiseFilter"%3E%3CfeTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" stitchTiles="stitch"/%3E%3C/filter%3E%3Crect width="100%25" height="100%25" filter="url(%23noiseFilter)" opacity="0.035"/%3E%3C/svg%3E');
    background-attachment: fixed;
    color: #e2e8f0;
}
[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Adjust Streamlit padding and font */
.block-container {
    padding-top: 1rem !important; 
    padding-bottom: 3rem !important;
    max-width: 1050px !important;
    font-family: 'Inter', sans-serif;
}

/* Base text elements */
p, div, span, a {
    font-family: 'Inter', sans-serif;
}

.serif {
    font-family: 'Playfair Display', serif !important;
}

/* --- Floating Navbar --- */
.navbar {
    position: sticky;
    top: 1.5rem;
    z-index: 1000;
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 95%;
    max-width: 1050px;
    margin: 0 auto 4rem auto; 
    padding: 14px 32px; 
    background-color: rgba(15, 23, 42, 0.4);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 9999px;
    box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.5);
    transition: background-color 0.3s ease;
}

.nav-left {
    display: flex;
    align-items: center;
    gap: 10px; 
    text-decoration: none !important;
}

.nav-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #60a5fa;
    box-shadow: 0 0 12px #60a5fa, 0 0 4px #93c5fd;
    display: inline-block;
}

.nav-left-text {
    font-weight: 800; /* Bolder presence */
    font-size: 1.5rem; /* Noticeably larger than links */
    letter-spacing: -0.03em;
    background: linear-gradient(90deg, #ffffff 0%, #e0e7ff 40%, #93c5fd 100%); /* Stronger premium highlight */
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: drop-shadow(0 0 12px rgba(147, 197, 253, 0.25)); /* Noticeable glow */
}

.nav-right {
    display: flex;
    align-items: center;
    gap: 32px; 
}

.nav-link {
    color: #64748b !important; /* Dimmer for higher logo contrast */
    text-decoration: none !important; 
    border-bottom: none !important;
    font-size: 0.85rem;
    font-weight: 500;
    transition: all 0.2s ease;
}

.nav-link:hover {
    color: #f8fafc !important; /* Brighter on hover */
    text-decoration: none !important;
    border-bottom: none !important;
    text-shadow: 0 0 12px rgba(248, 250, 252, 0.4);
}

.nav-btn {
    background: linear-gradient(180deg, #3b82f6, #2563eb);
    color: white !important;
    text-decoration: none !important;
    border-bottom: none !important;
    padding: 8px 22px;
    border-radius: 9999px;
    font-size: 0.85rem;
    font-weight: 500;
    transition: all 0.2s ease;
    box-shadow: 0 4px 12px -2px rgba(59, 130, 246, 0.4), inset 0 1px 0 rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.05);
}

.nav-btn:hover {
    background: linear-gradient(180deg, #60a5fa, #3b82f6);
    text-decoration: none !important;
    border-bottom: none !important;
    box-shadow: 0 6px 18px -2px rgba(59, 130, 246, 0.6), inset 0 1px 0 rgba(255,255,255,0.25);
    transform: translateY(-1px);
}

/* Hide Streamlit link styling artifacts globally */
div[data-testid="stAppViewContainer"] .navbar a, 
div[data-testid="stAppViewContainer"] .navbar a:hover, 
div[data-testid="stAppViewContainer"] .navbar a:active, 
div[data-testid="stAppViewContainer"] .navbar a:visited,
.navbar a p, .navbar a span { 
    border-bottom: none !important; 
    text-decoration: none !important; 
}

/* --- Hero Section --- */
.hero-wrapper {
    text-align: center;
    margin-bottom: 3.5rem;
    display: flex;
    flex-direction: column;
    align-items: center;
}

.hero-badge {
    display: inline-flex;
    align-items: center;
    padding: 6px 14px;
    background-color: rgba(148, 163, 184, 0.05);
    border: 1px solid rgba(148, 163, 184, 0.15);
    border-radius: 9999px;
    color: #94a3b8;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.08em;
    margin-bottom: 2.5rem;
    text-transform: uppercase;
    backdrop-filter: blur(4px);
}

.hero-title {
    font-size: 4.2rem;
    font-weight: 500;
    line-height: 1.25;
    color: #f1f5f9;
    margin-bottom: 1.5rem;
    letter-spacing: 0.01em;
    overflow: visible;
    padding-right: 0.2em;
}

.hero-title span {
    font-style: italic;
    font-weight: 600;
    display: inline-block;
    padding-right: 0.15em;
    padding-left: 0.05em;
    background: linear-gradient(90deg, #93c5fd, #e0e7ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: drop-shadow(0 0 15px rgba(147, 197, 253, 0.3));
}

.hero-subtitle {
    font-size: 1.1rem;
    font-weight: 300;
    color: #94a3b8;
    max-width: 520px;
    margin: 0 auto 3.5rem auto;
    line-height: 1.7;
}

/* --- Mac-style Chat Window --- */
.mac-window {
    background-color: #0b0e14;
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 12px;
    box-shadow: 0 30px 60px -15px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(255,255,255,0.02);
    overflow: hidden;
    margin: 0 auto 8rem auto;
    max-width: 800px;
}

.mac-header {
    background-color: #0e121a;
    padding: 12px 18px;
    display: flex;
    align-items: center;
    border-bottom: 1px solid rgba(255, 255, 255, 0.03);
}

.mac-dots {
    display: flex;
    gap: 8px;
}

.mac-dot {
    width: 11px;
    height: 11px;
    border-radius: 50%;
    opacity: 0.8;
}
.dot-red { background-color: #ff5f56; }
.dot-yellow { background-color: #ffbd2e; }
.dot-green { background-color: #27c93f; }

.chat-body {
    padding: 36px 44px;
    display: flex;
    flex-direction: column;
    gap: 30px;
}

.chat-row {
    display: flex;
    gap: 18px;
    align-items: flex-start;
}

.avatar {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.85rem;
    font-weight: 500;
    flex-shrink: 0;
}

.avatar-user {
    background-color: #3b82f6;
    color: white;
}

.avatar-ai {
    background-color: #1a202c;
    color: #94a3b8;
    transform: rotate(45deg);
    border-radius: 8px;
}
.avatar-ai span {
    transform: rotate(-45deg);
    font-size: 13px;
}

.msg-bubble {
    padding: 16px 22px;
    border-radius: 8px;
    font-size: 0.95rem;
    font-weight: 300;
    line-height: 1.6;
    max-width: 85%;
}

.msg-user {
    background-color: #151a23;
    color: #e2e8f0;
    border: 1px solid rgba(255,255,255,0.02);
}

.msg-ai {
    background-color: transparent;
    color: #cbd5e1;
    padding: 8px 0 0 0;
}

.source-chips {
    display: flex;
    gap: 10px;
    margin-top: 16px;
}

.source-chip {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 10px;
    background-color: rgba(16, 185, 129, 0.05);
    border: 1px solid rgba(16, 185, 129, 0.15);
    border-radius: 4px;
    color: #34d399;
    font-size: 0.75rem;
    font-weight: 500;
}

/* --- Section Headings --- */
.section-heading {
    text-align: center;
    font-size: 2.6rem;
    font-weight: 500;
    color: #f1f5f9;
    margin-bottom: 4rem;
    letter-spacing: -0.01em;
}

/* --- Features Grid --- */
.features-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin-bottom: 9rem;
}

.feature-card {
    background-color: rgba(14, 18, 28, 0.3);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.02);
    border-radius: 14px;
    padding: 28px 24px;
    transition: all 0.3s ease;
    box-shadow: 0 10px 30px -15px rgba(0,0,0,0.4);
}

.feature-card:hover {
    background-color: rgba(20, 26, 40, 0.5);
    border-color: rgba(255, 255, 255, 0.05);
    transform: translateY(-2px);
    box-shadow: 0 15px 35px -15px rgba(0,0,0,0.6);
}

.feature-icon {
    font-size: 1.1rem;
    margin-bottom: 16px;
}
.icon-lock { color: #94a3b8; }
.icon-lightning { color: #f97316; }
.icon-clip { color: #94a3b8; }
.icon-folder { color: #fbbf24; }
.icon-globe { color: #94a3b8; }
.icon-chat { color: #d8b4fe; }

.feature-title {
    font-size: 1.05rem;
    font-weight: 500;
    color: #f1f5f9;
    margin-bottom: 8px;
}

.feature-desc {
    color: #64748b;
    font-size: 0.85rem;
    font-weight: 300;
    line-height: 1.6;
}

/* --- How It Works --- */
.steps-wrapper {
    display: flex;
    justify-content: space-between;
    gap: 28px;
    margin-bottom: 8rem;
}

.step-card {
    flex: 1;
    padding: 0;
    background-color: transparent;
    border: none;
}

.step-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    background-color: rgba(59, 130, 246, 0.1);
    color: #60a5fa;
    font-size: 0.75rem;
    font-weight: 600;
    border-radius: 6px;
    margin-bottom: 16px;
}

.step-title {
    font-size: 1.05rem;
    font-weight: 500;
    color: #f1f5f9;
    margin-bottom: 10px;
}

.step-desc {
    color: #64748b;
    font-size: 0.85rem;
    font-weight: 300;
    line-height: 1.6;
}

/* --- CTA Section --- */
.cta-wrapper {
    text-align: center;
    padding: 5.5rem 2rem 4rem 2rem;
    margin: 0 auto;
    max-width: 900px;
    background-color: rgba(255, 255, 255, 0.015);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.02);
    border-top: 1px solid rgba(255, 255, 255, 0.05);
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
    border-radius: 24px;
    position: relative;
    z-index: 10;
}

.cta-title {
    font-size: 2.8rem;
    font-weight: 500;
    color: #f8fafc;
    margin-bottom: 1.2rem;
    text-shadow: 0 0 40px rgba(147, 197, 253, 0.1);
}

.cta-subtitle {
    color: #94a3b8;
    font-weight: 300;
    font-size: 1.05rem;
    margin-bottom: 3.5rem;
}

/* --- Streamlit Button Overrides --- */
div.stButton > button:first-child {
    background: linear-gradient(180deg, #3b82f6, #2563eb);
    color: white;
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 8px;
    padding: 0.85rem 2.8rem;
    font-weight: 500;
    font-size: 1.05rem;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px -3px rgba(59, 130, 246, 0.4), inset 0 1px 0 rgba(255,255,255,0.15);
}

div.stButton > button:first-child:hover {
    background: linear-gradient(180deg, #60a5fa, #3b82f6);
    box-shadow: 0 8px 30px -4px rgba(59, 130, 246, 0.6), inset 0 1px 0 rgba(255,255,255,0.2);
    transform: translateY(-2px);
    border-color: rgba(255,255,255,0.2);
}
</style>
""", unsafe_allow_html=True)

def main():
    # --- FLOATING NAVBAR ---
    st.markdown("""
    <div class="navbar">
        <a href="#" class="nav-left">
            <span class="nav-dot"></span>
            <span class="nav-left-text">DocuMind</span>
        </a>
        <div class="nav-right">
            <a href="#features" class="nav-link">Features</a>
            <a href="#how-it-works" class="nav-link">How it works</a>
            <a href="#demo" class="nav-link">Demo</a>
            <a href="/chat" target="_self" class="nav-btn">Try Now</a>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- HERO SECTION ---
    st.markdown("""
    <div class='hero-wrapper'>
        <div class='hero-badge'>• 100% Offline • Private • Open Source</div>
        <div class='hero-title serif'>Your documents,<br><span>intelligently</span> answered.</div>
        <div class='hero-subtitle'>Upload your PDFs, notes, and research. Ask anything. Get cited answers — powered by a local AI, with zero data leaving your machine.</div>
    </div>
    """, unsafe_allow_html=True)

    # Hero Button
    _, col_hero_btn, _ = st.columns([1.5, 1, 1.5])
    with col_hero_btn:
        if st.button("✦ Try Now — it's free", key="btn_hero", use_container_width=True):
            st.switch_page("pages/chat.py")
            
    st.markdown("<br><br>", unsafe_allow_html=True)

    # --- DEMO CHAT BOX ---
    st.markdown("""
    <div id='demo' class='mac-window scroll-anchor'>
        <div class='mac-header'>
            <div class='mac-dots'>
                <div class='mac-dot dot-red'></div>
                <div class='mac-dot dot-yellow'></div>
                <div class='mac-dot dot-green'></div>
            </div>
        </div>
        <div class='chat-body'>
            <div class='chat-row'>
                <div class='avatar avatar-user'>U</div>
                <div class='msg-bubble msg-user'>What are the key findings from the Q3 research report regarding market expansion?</div>
            </div>
            <div class='chat-row'>
                <div class='avatar avatar-ai'><span>✦</span></div>
                <div class='msg-bubble msg-ai'>
                    The Q3 report identifies three primary markets for expansion: Southeast Asia (+34% YoY), LATAM (+18%), and Eastern Europe. The report recommends prioritising Vietnam and Indonesia given lower competitive density and strong mobile-first consumer behaviour.
                    <div class='source-chips'>
                        <div class='source-chip'>📄 Q3_Report.pdf · p.12</div>
                        <div class='source-chip'>📄 Market_Analysis.pdf · p.4</div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- FEATURES SECTION ---
    st.markdown("<div id='features' class='section-heading serif scroll-anchor'>Everything you need to understand your<br>documents</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='features-grid'>
        <div class='feature-card'>
            <div class='feature-icon icon-lock'>🔒</div>
            <div class='feature-title'>Fully Private</div>
            <div class='feature-desc'>Your files never leave your machine. No cloud, no API keys, no telemetry — ever.</div>
        </div>
        <div class='feature-card'>
            <div class='feature-icon icon-lightning'>⚡</div>
            <div class='feature-title'>Instant Retrieval</div>
            <div class='feature-desc'>FAISS vector search finds relevant passages in milliseconds across thousands of pages.</div>
        </div>
        <div class='feature-card'>
            <div class='feature-icon icon-clip'>📎</div>
            <div class='feature-title'>Source Citations</div>
            <div class='feature-desc'>Every answer links back to the exact document and page it came from. Trust, verified.</div>
        </div>
        <div class='feature-card'>
            <div class='feature-icon icon-folder'>📁</div>
            <div class='feature-title'>Multi-format</div>
            <div class='feature-desc'>Upload PDFs, plain text, and Word documents. Mix and match — search across all at once.</div>
        </div>
        <div class='feature-card'>
            <div class='feature-icon icon-globe'>🌐</div>
            <div class='feature-title'>Local LLM</div>
            <div class='feature-desc'>Runs on Llama 3, Mistral, Phi-3 and more via Ollama. Swap models without code changes.</div>
        </div>
        <div class='feature-card'>
            <div class='feature-icon icon-chat'>💬</div>
            <div class='feature-title'>Chat History</div>
            <div class='feature-desc'>Multiple sessions, persistent history, new-chat in one click. Your knowledge, organised.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- HOW IT WORKS SECTION ---
    st.markdown("<div id='how-it-works' class='section-heading serif scroll-anchor'>From upload to answer in seconds</div>", unsafe_allow_html=True)
    st.markdown("""
    <div class='steps-wrapper'>
        <div class='step-card'>
            <div class='step-number'>01</div>
            <div class='step-title'>Upload your documents</div>
            <div class='step-desc'>Drag in any PDF, TXT, or DOCX file. DocuMind parses and chunks them automatically.</div>
        </div>
        <div class='step-card'>
            <div class='step-number'>02</div>
            <div class='step-title'>Instant embedding</div>
            <div class='step-desc'>Each chunk is encoded into a semantic vector using a local SentenceTransformer model.</div>
        </div>
        <div class='step-card'>
            <div class='step-number'>03</div>
            <div class='step-title'>Ask anything</div>
            <div class='step-desc'>Your question is embedded, relevant chunks retrieved, and sent to your local LLM.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # --- FINAL CTA SECTION ---
    st.markdown("""
    <div class='cta-wrapper'>
        <div class='cta-title serif'>Ready to explore your knowledge?</div>
        <div class='cta-subtitle'>No sign-up. No internet. Just you and your documents.</div>
    """, unsafe_allow_html=True)
    
    _, col_cta, _ = st.columns([1.5, 1, 1.5])
    with col_cta:
        st.markdown("<div style='margin-top: -5rem; z-index: 10; position: relative;'>", unsafe_allow_html=True)
        if st.button("✦ Try Now — it's free", key="btn_cta", use_container_width=True):
            st.switch_page("pages/chat.py")
        st.markdown("</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
