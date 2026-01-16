import streamlit as st

# Function to turn Lua into \byte format (Roblox Executor Grade)
def to_lua_bytes(lua_code):
    # This turns characters into numeric bytes. 
    # No base64, no imports. Pure Lua.
    return "".join(f"\\{ord(c)}" for c in lua_code)

st.set_page_config(page_title="Ziv's Lua Scrambler", page_icon="🌙")

st.title("🌙 Ziv's Public Lua Obfuscator")
st.write("Paste your Lua script below to get a **Loadstring** for Roblox Executors.")

# Input for the Lua code
user_lua = st.text_area("Paste your Lua Script here:", height=300, placeholder='print("Hello World")')

if st.button("🚀 GENERATE EXECUTOR CODE"):
    if user_lua:
        scrambled = to_lua_bytes(user_lua)
        
        # This adds your credit on the first line and then the loadstring
        # \n ensures the code starts on a fresh line so the comment doesn't break it
        final_output = f'--made by df4n\nloadstring("{scrambled}")()'
        
        st.subheader("Copy to Executor:")
        st.code(final_output, language="lua")
        st.success("Successfully obfuscated! Your credit 'made by df4n' is at the top.")
    else:
        st.error("Please enter code first!")