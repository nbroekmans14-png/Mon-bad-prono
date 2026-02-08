import streamlit as st
import pandas as pd
import datetime

# Title and Sidebar
st.title("Prédictions de Badminton")
st.sidebar.title("Zone de l'Arbitre")

# Referee Input
st.sidebar.header("Entrées de l'Arbitre")
match_dates = st.sidebar.date_input("Dates des matchs", value=datetime.date.today(), max_value=datetime.date.today())
referee_name = st.sidebar.text_input("Nom de l'Arbitre")

# Player Predictions
st.header("Interface des Joueurs")
players = st.text_input("Noms des Joueurs (séparés par des virgules)").split(',')
matches = 8  # Number of matches
predictions = {} 

for match_number in range(1, matches + 1):
    match_prediction = st.selectbox(f"Prédiction pour le Match {match_number}", ["Joueur 1", "Joueur 2"], key=match_number)
    predictions[f'Match {match_number}'] = match_prediction

# Display Predictions
if st.button("Afficher les Prédictions"):
    st.write("Prédictions:", predictions)

# Leaderboard Display
st.header("Classement")
# Placeholder for leaderboard, which can be populated with actual data if available
leaderboard = {
    "Joueur": ["Joueur A", "Joueur B", "Joueur C"],
    "Points": [10, 8, 5]
}
leaderboard_df = pd.DataFrame(leaderboard)
st.table(leaderboard_df)

# Save Predictions to classement.csv
if st.button("Sauvegarder les Prédictions"):
    predictions_df = pd.DataFrame([predictions])
    predictions_df.to_csv("classement.csv", index=False)
    st.success("Prédictions sauvegardées dans classement.csv")