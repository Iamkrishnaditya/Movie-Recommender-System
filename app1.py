import streamlit as st
import pickle
def recommend(
movies_index = new_df[new_df['title'] == movies].index[0]

    distances = similarity[movies_index]
    movies_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    for i in movies_list:
        print(new_df.iloc[i[0]].title)
)
movies_list = pickle.load(open('movies.pkl' , 'rb'))
movies_list = movies_list['title'].values

option = st.selectbox(
    "Choose a Movie",  # Label for the dropdown
    movies_list  # List of options
)

st.write("Movie:", option)
if st.button('Recommend'):
    recommend()