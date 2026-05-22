from flask import Flask, render_template, request, redirect, url_for, session
import pickle

with open("movies.pkl", "rb") as file:
    df = pickle.load(file)

with open("similarity.pkl", "rb") as file:
    similarity = pickle.load(file)


def movie_recommender(movie):
    similar_movies = []
    # get the user input movie's index in our DF
    position = df.index[df['title'] == movie][0]

    # similar movies list and there scores
    similar_movies_vectors = sorted(list(enumerate(similarity[position].tolist())), reverse=True, key=lambda x: x[1])[:6]
    similar_movies_vectors.pop(0)

    # since the movies where enumerated they are stored as tuples with index and the scores but we only want the indexes
    similar_movies_indexes = [i[0] for i in similar_movies_vectors]

    for row_index in similar_movies_indexes:
        similar_movies.append(df.iloc[row_index]['title'])

    return similar_movies

app = Flask(__name__)
app.secret_key = "HelloMotherFucker"

@app.route('/', methods=['POST', "GET"])
def index():
    if request.method == "POST":
        movie_name = request.form.get("search")
        session['similar_movies'] = movie_recommender(movie_name)
        return redirect(url_for("results"))
    
    return render_template("index.html")

@app.route('/results', methods=['GET'])
def results():
    return render_template("results.html", similar_movies=session['similar_movies'])

if __name__ == "__main__":
    app.run(debug=True)