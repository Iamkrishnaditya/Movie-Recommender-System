import pickle
import numpy as np
import pandas as pd
import ast
import nltk
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)
movies = pd.read_csv("tmdb_5000_movies.csv")
credits = pd.read_csv("tmdb_5000_credits.csv")
movies= movies.merge(credits,on='title')
movies = movies[['id', 'title' , 'overview' , 'genres' , 'keywords' , 'cast' , 'crew']]
#generes id keyword title overview cast crew
movies.dropna(inplace=True)
print(movies.isnull().sum())
movies.iloc[0].genres
def convert(obj):
    L = []
    for i in ast.literal_eval(obj):
        L.append(i['name']) 
    return L
movies['genres']=movies['genres'].apply(convert)
movies['keywords'] = movies['keywords'].apply(convert)
print(movies['cast'])
def convert3(obj):
    L = []
    counter = 0
    for i in ast.literal_eval(obj):
        if counter != 3:
            L.append(i['name'])
            counter+=1
        else:
            break 
    return L
movies['cast'].apply(convert3)
movies['cast'] = movies['cast'].apply(convert3)
def fetch_director(obj):
    L=[]
    for i in ast.literal_eval(obj):
        if i['job'] == 'Director':
            L.append(i['name'])
            break
    return L
print(movies['crew'].apply(fetch_director))
movies['overview'] = movies['overview'].apply(lambda x:x.split())
movies['genres'] = movies['genres'].apply(lambda x:[i.replace(" ","") for i in x ])
movies['keywords'] = movies['keywords'].apply(lambda x:[i.replace(" ","") for i in x ])
movies['cast'] = movies['cast'].apply(lambda x:[i.replace(" ","") for i in x ])
movies['crew'] = movies['crew'].apply(lambda x:[i.replace(" ","") for i in x ])
movies['tags'] = movies['cast']+ movies['crew']+movies['genres']+movies['keywords']+movies['overview']
movies['tags'] = movies['tags'].apply(lambda x: " ".join(x).lower())
new_df = movies[['id' , 'title' , 'tags']]
new_df['tags'].apply(lambda x:" ".join(x))
from sklearn.feature_extraction.text import CountVectorizer
cv = CountVectorizer(max_features=5000, stop_words='english')
vector = cv.fit_transform(new_df['tags']).toarray()
print(cv.get_feature_names_out())
from nltk.stem.porter import PorterStemmer
ps = PorterStemmer()
def stem(text):
    y = []
    for i in text.split():
        y.append(ps.stem(i))
    return " ".join(y)
new_df['tags'].apply(stem)
from sklearn.metrics.pairwise import cosine_similarity
similarity = cosine_similarity(vector)
print(cosine_similarity(vector).shape)
def recommend(movies):
    movies_index = new_df[new_df['title'] == movies].index[0]
    distances = similarity[movies_index]
    movies_list = sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    for i in movies_list:
        print(new_df.iloc[i[0]].title)
recommend('Avatar')    
pickle.dump(new_df,open('movies.pkl' , 'wb'))