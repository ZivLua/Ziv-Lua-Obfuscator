import streamlit as st

# Function to turn Lua into \byte format
def to_lua_bytes(lua_code):
    return "".join(f"\\{ord(c)}" for c in lua_code)

st.set_page_config(page_title="Ziv's Lua Scrambler", page_icon="🌙")

st.title("🌙 Ziv's Public Lua Obfuscator")
st.write("Paste your Lua script below to get a **Loadstring** for Roblox Executors.")

# Input for the Lua code
user_lua = st.text_area("Paste your Lua Script here:", height=300, placeholder='print("Hello World")')

# --- BUTTON ROW ---
# Creates two equal columns for the buttons
col1, col2 = st.columns(2)

with col1:
    generate_btn = st.button("🚀 GENERATE EXECUTOR CODE", use_container_width=True)

with col2:
    # REPLACE THE LINK BELOW WITH YOUR ACTUAL DISCORD INVITE LINK
    st.link_button(" JOIN MY DISCORD", "https://discord.gg/5xtaxr8a", use_container_width=True)

# --- LOGIC ---
if generate_btn:
    if user_lua:
        scrambled = to_lua_bytes(user_lua)
        
        # Adds your credit signature
        final_output = f'--made by df4n\nloadstring("{scrambled}")()'
        
        st.subheader("Copy to Executor:")
        st.code(final_output, language="lua")
        st.success("Successfully obfuscated! Your credit 'made by df4n' is at the top.")
    else:
        st.error("Please enter code first!")
