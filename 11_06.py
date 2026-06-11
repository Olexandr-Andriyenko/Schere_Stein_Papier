import streamlit as st
import random

st.title("Schere, Stein, Papier")
st.write("Wer zuerst 5 Punkte hat, gewinnt!")

if "punkte_spieler" not in st.session_state:
    st.session_state.punkte_spieler = 0

if "punkte_computer" not in st.session_state:
    st.session_state.punkte_computer = 0

ascii_grafiken = ["""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
""",
"""
    _______
---'   ____)____
          ______)
          _______)
          _______)
---.__________)
""",
"""
    _______
---'   ____)____
          ______)
        __________)
      (____)
---.__(___)
"""
]

if st.session_state.punkte_spieler >= 5:
    st.success("Du hast gewonnen!")
    st.balloons()
    if st.button("Nochmal spielen"):
        st.session_state.punkte_spieler = 0
        st.session_state.punkte_computer = 0
        st.rerun()
elif st.session_state.punkte_computer >= 5:
    st.error("Der Computer gewinnt!")
    if st.button("Nochmal spielen"):
        st.session_state.punkte_spieler = 0
        st.session_state.punkte_computer = 0
        st.rerun()
else:
    auswahl_text = st.selectbox(
        "Wähle deine Geste aus: ",
        ["0 - Stein", "1 - Papier", "2 - Schere"]
    )

    mein_zug = int(auswahl_text[0])
    if st.button("Spielen"):
        computer_zug = random.randint(0, 2)
        col1, col2 = st.columns(2)
        with col1:
            st.text("Deine Auswahl:")
            st.code(ascii_grafiken[mein_zug])
        with col2:
            st.text("Computers Auswahl:")
            st.code(ascii_grafiken[computer_zug])
    
        # Auswertung:
        if mein_zug == computer_zug:
            st.info("Es ist Unentschieden")
        elif (mein_zug == 0 and computer_zug == 2) or \
            (mein_zug == 1 and computer_zug == 0) or \
            (mein_zug == 2 and computer_zug == 1):
                st.success("Du gewinnst diese Runde!")
                st.session_state.punkte_spieler += 1
            
                if st.session_state.punkte_spieler >=5:
                    st.rerun()
        else:
            st.error("Der Computer gewinnt diese Runde!")
            st.session_state.punkte_computer += 1
            if st.session_state.punkte_computer >=5:
                st.rerun()

st.subheader("Aktueller Puntkestand")    
score_col1, score_col2 = st.columns(2)
score_col1.metric(
    "Dein Score:",
    st.session_state.punkte_spieler
)
score_col2.metric(
    "Computers Score:",
    st.session_state.punkte_computer
)


    