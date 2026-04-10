from flask import Flask, render_template, request
import pickle
import numpy as np

popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('books.pkl', 'rb'))
similarity_score = pickle.load(open('similarity_score.pkl', 'rb'))

app = Flask(__name__)


@app.route('/')
def index():
    # Zip the separate columns into a list of tuples: (title, author, image, votes, rating)
    books_data = list(zip(
        popular_df['Book-Title'].values,
        popular_df['Book-Author'].values,
        popular_df['Image-URL-M'].values,
        popular_df['num_ratings'].values,
        popular_df['avg_ratings'].values,
    ))
    return render_template('index.html', books=books_data)


@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')


@app.route('/recommend_books', methods=['POST'])
def recommend():
    user_input = request.form.get('user_input')

    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(
        list(enumerate(similarity_score[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    data = []
    for i in similar_items:
        temp_df = books[books['Book-Title'] == pt.index[i[0]]].drop_duplicates('Book-Title')
        title  = temp_df['Book-Title'].values[0]
        author = temp_df['Book-Author'].values[0]
        image  = temp_df['Image-URL-M'].values[0]
        data.append([title, author, image])  # data[n][0], [1], [2] matches recommend.html

    return render_template('recommend.html', data=data)


if __name__ == '__main__':
    app.run(debug=True)