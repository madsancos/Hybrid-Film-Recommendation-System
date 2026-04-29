import streamlit as st
import pandas as pd
import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics.pairwise import cosine_similarity

# 1. Sayfa Yapılandırması
st.set_page_config(page_title="Hibrit Tavsiye Motoru", layout="wide")

# 2. Kaynak Yükleme ve Hazırlık
@st.cache_resource
def load_resources():
    # Veri yükle
    df = pd.read_csv('ml-100k_kalici.csv')
    
    # Film isimlerini oku
    try:
        item_df = pd.read_csv('u.item', sep='|', encoding='latin-1', header=None, usecols=[0, 1], names=['movie_id', 'title'])
        movie_mapping = dict(zip(item_df['movie_id'], item_df['title']))
    except:
        movie_mapping = {} 
    
    # Pivot tablo
    pivot_df = df.pivot_table(index='movie_id', columns='user_id', values='rating').fillna(0)
    
    # Benzerlik Matrisi (Kosinüs)
    sim_matrix = cosine_similarity(pivot_df)
    sim_df = pd.DataFrame(sim_matrix, index=pivot_df.index, columns=pivot_df.index)
    
    return pivot_df, sim_df, movie_mapping

# Kaynakları yükle
pivot_table, sim_df, movie_mapping = load_resources()

# 3. Arayüz Tasarımı
st.title("🎬 Hibrit Film Tavsiye Sistemi")
st.markdown("İzlediğin filme göre benzer kullanıcıların tercihlerini analiz eder.")

movie_list = pivot_table.index.tolist()
secilen_film_id = st.selectbox("İzlediğin bir filmi seç:", movie_list, 
                                format_func=lambda x: movie_mapping.get(x, f"Film ID: {x}"))

if st.button("Tavsiye Al"):
    st.subheader(f"'{movie_mapping.get(secilen_film_id, secilen_film_id)}' izleyenler bunları da beğendi:")
    
    # Benzerlikleri al (Kendisi hariç ilk 5)
    benzerler = sim_df[secilen_film_id].sort_values(ascending=False).iloc[1:6]
    
    for film_id, score in benzerler.items():
        film_ismi = movie_mapping.get(film_id, f"Film ID: {film_id}")
        st.success(f"🎥 {film_ismi} (Benzerlik: %{score*100:.0f})")

st.markdown("---")
st.markdown("**Geliştirici:** Serdar ÖNAL | İnşaat Mühendisi & Yapay Zeka Geliştiricisi | 2026")