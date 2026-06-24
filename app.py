import streamlit as st
import time

# পেজ সেটআপ (ব্রাউজারের ট্যাবে লাভ ইমোজি দেখাবে)
st.set_page_config(page_title="For My Special Someone ❤️", page_icon="💖", layout="centered")

# কাস্টম সিএসেস (ডিজাইন সুন্দর করার জন্য)
st.markdown("""
    <style>
    .main {
        background-color: #fff5f5;
    }
    h1 {
        color: #ff4b4b;
        text-align: center;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .romantic-text {
        font-size: 20px;
        color: #4a4a4a;
        text-align: center;
        line-height: 1.6;
        font-style: italic;
    }
    .special-box {
        background-color: #ffe6e6;
        border-left: 5px solid #ff4b4b;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        font-size: 18px;
        color: #d63031;
        font-weight: bold;
        margin-top: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# সুন্দর একটা অ্যানিমেটেড হেডিং
st.markdown("<h1>Our Little Magical World ✨</h1>", unsafe_allow_html=True)
st.write("---")

# রোমান্টিক চিরকুট বা মেসেজ
st.markdown("""
<div class='romantic-text'>
    "তুমি হলে আমার জীবনের সেই স্পেশাল মানুষ, যে আমার পুরো দুনিয়াটা সুন্দর করে দিয়েছে।<br>
    আজকের এই দিনটা, আর এই ছোট্ট ওয়েবসাইটটা শুধু তোমার মুখে এক চিলতে হাসি ফোটানোর জন্য।" 🌹
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("")

# তোদের দুইজনের ছবি সুন্দর করে পাশাপাশি দেখানোর ব্যবস্থা
col1, col2 = st.columns(2)

with col1:
    # তোর ছবির নাম bower_jamai এবং ক্যাপশন
    st.image("bower_jamai.png", caption="তুমার জামাই 🥰", use_container_width=True)

with col2:
    # তোর বউয়ের ছবির ক্যাপশন চেঞ্জ করে দেওয়া হলো
    st.image("amar_bow.png", caption="amar sob amar prithibi 🌍❤️", use_container_width=True)

st.write("---")

# ইন্টারঅ্যাক্টিভ সারপ্রাইজ বাটন (তোর প্ল্যান অনুযায়ী)
st.write("### 🎁 নিচে বাটনে একটা ক্লিক করে দেখ তো কী হয়...")

if st.button("Click for a Surprise! ❤️"):
    # বেলুন উড়বে স্ক্রিনে!
    st.balloons()
    
    # একটা খালি স্পেস তৈরি করে সেখানে লেখাগুলো এক এক করে পাল্টাবে
    box_placeholder = st.empty()
    
    # ১. মাই সুন্দরী বউ
    box_placeholder.markdown("<div class='special-box'>✨ My sundori bow ✨</div>", unsafe_allow_html=True)
    time.sleep(2.0)
    
    # ২. আমার মায়াবতী
    box_placeholder.markdown("<div class='special-box'>💖 Amar mayaboti 💖</div>", unsafe_allow_html=True)
    time.sleep(2.0)
    
    # ৩. মায়াদীর আম্মু আদমের আম্মু
    box_placeholder.markdown("<div class='special-box'>🍼 Mayadir ammu, adomer ammu... 🍼</div>", unsafe_allow_html=True)
    time.sleep(2.5)
    
    # ৪. ফাইনাল উম্মম্মাহ এবং আই লাভ ইউ
    box_placeholder.markdown("<div class='special-box'>💋 Ummmmmmmah!!!!! 😘<br><br>❤️ I LOVE YOU ❤️</div>", unsafe_allow_html=True)
    time.sleep(3.5)
    
    # ৫. বক্সটা অফ হয়ে যাবে
    box_placeholder.empty()
    
    st.success("সারপ্রাইজটা কেমন লাগলো জানাইও! 😉💖")