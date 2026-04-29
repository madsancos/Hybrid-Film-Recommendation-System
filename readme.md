<div align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/MovieLens-FF6600?style=for-the-badge&logo=dice&logoColor=white" />
</div>

# 🎬 Hibrit Film Tavsiye Sistemi (Hybrid Recommender)

Bu proje, sektör standartı olan **MovieLens 100k** veri setini kullanarak geliştirilmiş; **İçerik Tabanlı (Content-Based)** ve **İşbirlikçi Filtreleme (Collaborative Filtering)** yöntemlerini harmonize eden ileri seviye bir tavsiye motorudur.

## 🏗️ Sistem Mimarisi ve Hibrit Yaklaşım

Sistem, tek bir modelin sınırlamalarını aşmak için iki farklı matematiksel yaklaşımı birleştirir:

### 1. İçerik Tabanlı Filtreleme (Content-Based)
* **Metodoloji:** Filmlerin tür (genre) ve meta verileri üzerinden benzerlik analizi yapılır.
* **Algoritma:** `Cosine Similarity` kullanılarak filmler arasındaki vektörel mesafe ölçülür. İzlenen bir filmin içeriksel ikizleri bulunur.

### 2. İşbirlikçi Filtreleme (Collaborative Filtering)
* **Metodoloji:** Kullanıcı-Film matrisi üzerinden gizli tercihler analiz edilir.
* **Algoritma:** **SVD (Singular Value Decomposition)** kullanılarak matris ayrıştırma işlemi yapılır. Bu sayede kullanıcının henüz izlemediği ama benzer beğeni profiline sahip kişilerin sevdiği filmler "Gizli Faktörler" (Latent Factors) üzerinden tahmin edilir.



## 🛠️ Teknik Yetenekler (Tech Stack)

| Kategori | Teknoloji |
| :--- | :--- |
| **Dil** | Python 3.11+ |
| **Veri Manipülasyonu** | Pandas, NumPy |
| **Makine Öğrenmesi** | Scikit-learn (TruncatedSVD, Cosine Similarity) |
| **Arayüz** | Streamlit |

## 📦 Kurulum ve Kullanım

1. Depoyu yerelinize klonlayın:
   ```bash
   git clone [https://github.com/madsancos/Hybrid-Film-Recommendation-System.git](https://github.com/madsancos/Hybrid-Film-Recommendation-System.git)
   ```

## 👤 Geliştirici
**Serdar ÖNAL**
*İnşaat Mühendisi & Yapay Zeka Geliştiricisi*  2026