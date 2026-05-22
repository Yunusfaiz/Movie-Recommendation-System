# Movie-Recommendation-System

This is a very simple Movie Recommendation System which uses python Machine Learning to Recommend 5 similar movies based on the user input.

## Demo of the System
<img width="1851" height="959" alt="home" src="https://github.com/user-attachments/assets/70b3bfc0-912b-4a51-bc30-f49d98a3ac50" />

<img width="1851" height="959" alt="results" src="https://github.com/user-attachments/assets/f1cad4ff-f9fe-4ba2-8f47-583ab9d082e1" />

## How It Works
The Movie Recommendation System is implemented on the TMDB 5000 movie dataset [TMDB 5000 Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata). We start by Loading in the dataset with pandas locally and extract the features we use to perform the recommendation system (Please check the notebook for reference), the features are then stored in a text column to pass it through the CountVectorizer and convert our tags into numbers for easy comparison with cosine similarity. The cosine similarity then takes the vectors from CountVectorizer and compares the movies against each other and returns the scores. The cosine similarity basically measures the angle between the movie vectors.

## Tech stack
- Pandas: for loading data and cleaning it
- Scikit-learn: Building the Base model
- Flask: Backend web framework
- HTML/CSS/JS: Frontend with the help of AI
- TMDB API: Retrieving the movie posters

## How To Run Locally
1. clone the repo
2. install the requirements from the requirements.txt 
3. Use Your Api key to retrieve the movie posters from TMDB
4. then run the app with flask


### SOCIALS
- LinkedIn:[Yunus Faiz](https://www.linkedin.com/in/yunus-faiz)
- Medium: [Abri Yunus](https://medium.com/@abriyunus60)
