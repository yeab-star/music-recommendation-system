# 🎵 Music Recommendation System

A machine learning-based music recommendation system that suggests songs based on user preferences. The project uses song similarity techniques to recommend music from a dataset of Spotify songs.

## 🚀 Features

- Recommend songs based on similarity
- Machine learning-powered recommendation engine
- Interactive web interface built with Python
- Uses Spotify song dataset
- Simple and easy-to-use interface

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Pickle

## 📁 Project Structure

```
smart.dj/
│── app.py
│── Model Training.ipynb
│── df.pkl
│── spotify_millsongdata.csv
│── README.md
│── .gitignore
```

## 📦 Installation

Clone the repository:

```bash
git clone https://github.com/yeab-star/music-recommendation-system.git
```

Move into the project directory:

```bash
cd music-recommendation-system
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 📊 Dataset

This project uses the Spotify song dataset for training and generating recommendations.

## ⚠️ Important Note

The file `similarity.pkl` is not included in this repository because it exceeds GitHub's file size limit (100 MB).

To recreate it, run the notebook:

```
Model Training.ipynb
```

This notebook generates the required similarity matrix used by the recommendation system.

## 👨‍💻 Author

**Yeabsira Asrat**

GitHub: https://github.com/yeab-star

---

⭐ If you found this project helpful, consider giving it a star!
