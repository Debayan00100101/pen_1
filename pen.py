import streamlit as st

st.set_page_config(page_title="Pen Shooting", page_icon="✒️")
st.html('<center><h1 style="font-size: 60px;">Pen Shooting</h1></center>')
st.subheader("✒️ How to create a Pen-Weapon")
st.write("__Pen Shooting/Pen Throwing__ is a fun game where you try to __throw__ a __pen__ into a __cup or target__.First you have to make a __pen-weapon__: １．Take a __swich pen__ and __open__ the front part and put a __spring__ in that particular part, 2. Take a __refill__ and put over the __spring__ and upon the __refill__ put a pen cap or other front part of a pen, 3. pull that cap of pen which was over the refill then make it free after __pulling__ 4. Now you have a __pen-weapon__, you can __shoot__ it by pulling the cap and __releasing__ it. Have fun shooting your pen!")
st.write("__[✒️ + spring + refill] + [✒️/pen-cap] = 'Pen-Weapon'__")
st.image("WIN_20250810_14_54_05_Pro.jpg", caption="Pen Shooting Example")

st.subheader("🖊️ Trowing techniques")
st.write("There are two techniques of Pen-Shooting: __Sky throwing__ & __Straight throwing__")
st.image("Screenshot 2025-08-10 181745.png")

st.subheader("🎓 Grades")
st.write("__Beginner__: 6 times chance to throw, distance: 5 fingers then it will increase by 1 finger in each turn, if '6 or 5' shot are successful then the __Beginner__ level ends.")
st.write("__Intermediate__: 5 times chance to throw, distance: 11 fingers then it will increase by 1 fingers in each turn, if '5 or 4' shot are successful then the __Intermediate__ level ends.")
st.write("__Advanced__: 4 times chance to throw, distance: 16 fingers then it will increase by 1 fingers in each turn, if '4 or 3' shot are successful then the __Advanced__ level ends.")
st.write("__Expert__: unlimited times chance to throw, distance: 20 fingers then it will increase by 1 fingers in each turn, if 1 shot is successful then the __Expert__ level ends.")
st.write("__Max__: unlimited times chance to throw, distance: 26 fingers then it will increase by 1 fingers in each turn, if 10 shot are successful then the __Max__ level ends.")
st.write("__Super__: unlimited times chance to throw, distance: 30 fingers then it will increase by 1 fingers in each turn, this level doesn't end.")

st.subheader("📊 Ratings")
st.write("For successful shot: 1 point, for unsuccessful shot: 0 points, then the total score will be added and it will be multiplied by 1000. Consider someone has 5 successful shots and 1 unsuccessful shot in beginner level, then the total score will be 5000. That one had 5 successful shots and 0 unsuccessful shots then his/her current __Rating__ will be 5000(pasts, 1 past or multiple past score of different levels)+5000(recently done).The score will be calculated by the formula: __score = (successful_shots / total_shots) * 1000__")

st.subheader("📈 Example Rating")
st.write("😁 Beginner: whatever done")
st.write("😀 Intermediate: Beginner + recently done")
st.write("😏 Advanced: Intermediate + recently done")
st.write("😅 Expert: Advanced + recently done")
st.write("😎 Max: Expert + recently done")
st.write("😉 Super: Max + recently done")

st.subheader("Controlling the Pen-Weapon speed/distance")
st.write("How much you pull the cap of the pen will determine how fast and how far the pen will go. The more you pull, the faster and farther it will go. You can adjust the speed and distance by pulling the cap more or less.")

st.subheader("✒️ Important Notes")
st.write("If mistakenly the pen cap or pen front part is released then it will be considered as a __shot__ and the score will be added. If the pen cap or pen front part is not released or if released but catched by someone then it will not be considered as a __shot__ and the score will not be added. The __pen-weapon__ can be made with any type of pen, but the __switch pen__ is recommended for better results. The __spring__ can be taken from any type of pen, but the __refill__ should be of the same type of pen as the one used to make the __pen-weapon__.")

st.subheader("Try my Mini AI Agent")
st.image("Screenshot 2025-08-02 150007.png")

st.write("---")
st.subheader("🎯 Key points")
st.write("- Enjoy this game ✅")
st.write("- Make sure to use a pen that is safe to throw ✅")
st.write("- Always aim for a safe target ✅")
st.write("- Practice your throwing technique for better accuracy ✅")
st.write("- Developed by __Debayan Das__, a __14-year-old__ student from __Indian__ __The Heritage School Rampurhat, WB__ ✅")
st.write("- You can try my AI Agent & other apps: https://max-ai-gemini.streamlit.app/")
