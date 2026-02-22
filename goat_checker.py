import nba_api
import streamlit as st
from nba_api.stats.static import players
from nba_api.stats.endpoints import playergamelog

player = st.text_input("Fav NBA player?")

if player: 
    matches = players.find_players_by_full_name(player)
    if matches: 
        gamelog = playergamelog.PlayerGameLog(player_id=matches[0]['id'])
        df = gamelog.get_data_frames()[0]
        points = df["PTS"]
        last5=df.head(5)
        points = last5["PTS"]
        average = points.mean()
        if average >= 15: 
            st.write("he MIGHT be GOATED")
        else: 
            st.write("he MIGHT be the ugly DUCKLING")