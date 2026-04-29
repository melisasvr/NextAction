import streamlit as st
from chain import get_next_action_chain, get_research_queries
from styles import inject_css

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NextAction",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False
if "lc_history" not in st.session_state:
    st.session_state.lc_history = []

# ── Inject CSS ────────────────────────────────────────────────────────────────
inject_css()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-title">⏱ Available Time</div>', unsafe_allow_html=True)
    available_time = st.radio(
        label="time",
        options=["15 min", "30 min", "1 hr", "2+ hrs"],
        index=1,
        label_visibility="collapsed",
    )

    st.markdown('<div class="sidebar-title" style="margin-top:18px;">⚡ Energy Level</div>', unsafe_allow_html=True)
    energy_level = st.select_slider(
        label="energy",
        options=["😴 Low", "😊 Medium", "🔥 High"],
        value="😊 Medium",
        label_visibility="collapsed",
    )

    st.markdown('<div class="sidebar-title" style="margin-top:18px;">📂 Category</div>', unsafe_allow_html=True)
    category = st.radio(
        label="category",
        options=["Projects", "Learning", "Health", "Career", "Personal Life", "Daily Tasks", "Other"],
        index=2,
        label_visibility="collapsed",
    )

    st.markdown("---")
    st.markdown('<div class="sidebar-title">💡 Extra Context</div>', unsafe_allow_html=True)
    extra_context = st.text_area(
        label="context",
        placeholder="Any extra info to help NextAction personalise your step…",
        height=90,
        label_visibility="collapsed",
    )

    st.markdown("---")
    if st.button("🗑 Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.lc_history = []
        st.rerun()

# ── Context string ────────────────────────────────────────────────────────────
user_context = (
    f"Category: {category} | Available time: {available_time} | Energy: {energy_level}"
    + (f" | Extra context: {extra_context}" if extra_context.strip() else "")
)

# ── Header ────────────────────────────────────────────────────────────────────
col_logo, col_spacer, col_toggle = st.columns([4, 5, 1])
with col_logo:
    st.markdown(
        """
        <div class="na-header">
          <div class="na-logo-icon">N</div>
          <div>
            <div class="na-logo-text">NextAction</div>
            <div class="na-tagline">Stuck, not lazy. Get one clear next step.</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col_toggle:
    mode_label = "☀️ Light" if st.session_state.dark_mode else "🌙 Dark"
    if st.button(mode_label, key="theme_btn"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

st.markdown('<hr class="na-divider"/>', unsafe_allow_html=True)

# ── Main layout ───────────────────────────────────────────────────────────────
chat_col, research_col = st.columns([3, 1], gap="medium")

# ── RIGHT: Research panel ─────────────────────────────────────────────────────
with research_col:
    st.markdown('<div class="panel-title">🔍 Research Helper</div>', unsafe_allow_html=True)

    last_queries = []
    last_topic = ""
    for msg in reversed(st.session_state.messages):
        if msg["role"] == "assistant" and msg.get("queries"):
            last_queries = msg["queries"]
            last_topic = msg.get("topic", category)
            break

    if last_queries:
        st.markdown('<div class="research-sub">Suggested searches</div>', unsafe_allow_html=True)
        for q in last_queries:
            st.markdown(f'<div class="search-chip">🔎 {q}</div>', unsafe_allow_html=True)

        st.markdown('<div class="research-sub" style="margin-top:14px;">Related visuals</div>', unsafe_allow_html=True)
        emojis = {
            "Health": "🏋️", "Learning": "📚", "Projects": "🛠️",
            "Career": "💼", "Personal Life": "🌱", "Daily Tasks": "✅", "Other": "💡"
        }
        icon = emojis.get(category, "💡")
        for label, em in [
            (f"{last_topic} overview", icon),
            ("Planning template", "📝"),
            ("Progress tracking", "🎯"),
        ]:
            st.markdown(
                f'<div class="img-thumb"><div style="font-size:26px;">{em}</div></div>'
                f'<div class="img-caption">{em} {label}</div>',
                unsafe_allow_html=True,
            )
    else:
        st.markdown(
            '<div class="research-empty">Send a message to see relevant search suggestions and resources here.</div>',
            unsafe_allow_html=True,
        )

# ── LEFT: Chat area ───────────────────────────────────────────────────────────
with chat_col:

    # Welcome screen
    if not st.session_state.messages:
        st.markdown(
            """
            <div style="text-align:center; padding: 48px 20px;">
              <div style="font-size:40px; margin-bottom:12px;">🎯</div>
              <div style="font-size:18px; font-weight:600; margin-bottom:8px;">What are you stuck on?</div>
              <div style="font-size:14px; opacity:0.55;">Describe your situation below and get one clear next step.</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Message history
    for i, msg in enumerate(st.session_state.messages):
        if msg["role"] == "user":
            st.markdown(
                f'<div class="msg-row-user"><div class="bubble-user">{msg["content"]}</div></div>',
                unsafe_allow_html=True,
            )
        else:
            action = msg.get("action", "")
            why    = msg.get("why", "")
            st.markdown(
                f"""
                <div class="ai-label-row">
                  <div class="ai-dot"></div>&nbsp;NextAction · Groq LLaMA 3.3
                </div>
                <div class="action-card">
                  <div class="action-card-label">✦ Your next step</div>
                  <div class="action-card-text">{action}</div>
                </div>
                <div class="why-box"><b>Why this?</b> {why}</div>
                """,
                unsafe_allow_html=True,
            )
            b1, b2, _ = st.columns([2, 3, 3])
            with b1:
                if st.button("✓ This feels right", key=f"ok_{i}", type="primary"):
                    st.toast("Great! Go take that step 🎯", icon="✅")
            with b2:
                if st.button("↺ Suggest something else", key=f"regen_{i}"):
                    for m in reversed(st.session_state.messages):
                        if m["role"] == "user":
                            st.session_state._regen = m["content"]
                            break
                    st.rerun()

    # Chat input
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    with st.form("chat_form", clear_on_submit=True):
        fc1, fc2 = st.columns([9, 1])
        with fc1:
            user_input = st.text_input(
                label="msg",
                placeholder="Describe what you're stuck on…",
                label_visibility="collapsed",
            )
        with fc2:
            submitted = st.form_submit_button("↑", use_container_width=True)

    regen = st.session_state.pop("_regen", None)

    trigger = None
    if submitted and user_input.strip():
        trigger = user_input.strip()
    elif regen:
        trigger = regen + " (please give me a completely different suggestion)"

    if trigger:
        msg_id = len(st.session_state.messages)
        st.session_state.messages.append({
            "role": "user",
            "content": trigger,
            "id": msg_id,
        })

        with st.spinner("Thinking of your next step…"):
            try:
                chain  = get_next_action_chain()
                result = chain.invoke({
                    "user_input": trigger,
                    "context": user_context,
                })
                action  = result.get("action", "")
                why     = result.get("why", "")
                queries = get_research_queries(trigger, category)

                st.session_state.messages.append({
                    "role": "assistant",
                    "action": action,
                    "why": why,
                    "queries": queries,
                    "topic": category,
                    "id": msg_id + 1,
                })
            except Exception as e:
                st.session_state.messages.pop()  # remove orphan user msg
                st.error(f"⚠️ API Error: {str(e)}")
                st.info("💡 Make sure your .env file has GROQ_API_KEY set correctly and run: pip install -U langchain-groq")

        st.rerun()