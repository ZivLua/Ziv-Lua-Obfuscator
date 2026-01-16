import streamlit as st
import random
import string

# --- THE VOID V12 ENGINE ---

def get_confusing_name():
    """Generates names like lIl11ll1 (barcode style)"""
    return "l" + "".join(random.choice("l1I") for _ in range(18))

def generate_safe_junk():
    """Generates junk that doesn't use 'local' to avoid register limits."""
    v = get_confusing_name()
    # We use a global table or just do calculations without assignments
    parts = [
        f"_G['{v}'] = (function() return ({random.randint(1,999)} * {random.randint(1,999)}) / 2 end)();",
        f"if ({random.randint(1,100)} == {random.randint(101,200)}) then print('{v}') end;",
        f"(function(...) local _ = ... end)({random.randint(1,1000)});",
        f"math.sin(math.rad({random.randint(1,360)})); -- NO_REG_LIMIT_GUARD",
        f"do local {get_confusing_name()} = 1 end;" # Nested 'do' blocks reset the local counter
    ]
    return random.choice(parts)

def build_void_v12(source_code):
    # Hex-encode the source to hide it
    encoded_source = "".join([f"\\{ord(c)}" for c in source_code])
    
    # Core Logic Names
    v_main = get_confusing_name()
    v_data = get_confusing_name()
    
    # THE VM CORE (Wrapped in a 'do' block to keep its registers separate)
    core_logic = [
        "do",
        f"  local {v_data} = '{encoded_source}'",
        f"  local {v_main} = (loadstring or load)({v_data})",
        f"  if {v_main} then",
        f"    pcall({v_main})",
        "  end",
        "end"
    ]

    final_output = []
    
    # Generate 1,500 lines of junk
    # We use 'do ... end' blocks every 50 lines to keep the engine healthy
    for i in range(1500):
        if i == 750: # Hide the real code exactly in the middle
            final_output.extend(core_logic)
        
        final_output.append(generate_safe_junk())
        
        if i % 50 == 0:
            final_output.append("do -- SCOPE_RESET")
            
    # Close all the 'do' blocks we opened
    for _ in range(30): 
        final_output.append("end")

    return "\n".join(final_output)

# --- UI ---
st.set_page_config(page_title="VOID V12", page_icon="💀")
st.title("💀 VOID V12 [Register Limit Fix]")
st.write("This version uses **Scope Isolation** to prevent the 'Limit 200' crash.")

user_input = st.text_area("Lua Script:", height=150, placeholder="print('Working now!')")

if st.button("🚀 GENERATE BYPASS SCRIPT"):
    if user_input:
        protected = build_void_v12(user_input)
        st.code(protected, language="lua")
        st.success(f"Generated {len(protected.splitlines())} lines. Ready for Roblox.")
