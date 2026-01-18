import streamlit as st
import pickle

# Load trained recommendation engine
similarity = pickle.load(open("similarity.pkl", "rb"))
data = pickle.load(open("data.pkl", "rb"))

st.title("📚 Book Recommendation Engine")

# Select item
selected_book = st.selectbox(
    "Select a book",
    data['title'].tolist()
)

# Recommendation logic
def recommend(book):
    index = data[data['title'] == book].index[0]
    distances = list(enumerate(similarity[index]))
    distances = sorted(distances, key=lambda x: x[1], reverse=True)

    recommended_books = []
    for i in distances[1:6]:
        recommended_books.append(data.iloc[i[0]]['title'])

    return recommended_books

# Button
if st.button("Recommend"):
    st.subheader("Recommended Books")
    for book in recommend(selected_book):
        st.write("👉", book)
