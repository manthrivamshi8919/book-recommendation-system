# Book Recommendation Engine

A Streamlit-based book recommendation system that suggests similar books based on title similarity using TF-IDF vectorization and cosine similarity.

## Features

- Interactive web interface built with Streamlit
- Content-based filtering using TF-IDF and cosine similarity
- Recommends 5 similar books based on selected book
- Clean and user-friendly interface

## Files Structure

- `app.py`: Main Streamlit application
- `Book_recom.py`: Training script for the recommendation engine
- `similarity.pkl`: Precomputed similarity matrix
- `data.pkl`: Processed book data
- `books.xls`: Raw book dataset

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```
   python -m venv myenv
   ```
3. Activate the virtual environment:
   - Windows: `myenv\Scripts\activate`
   - macOS/Linux: `source myenv/bin/activate`
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Train the recommendation engine (if needed):
   ```
   python Book_recom.py
   ```
2. Run the Streamlit app:
   ```
   streamlit run app.py
   ```

## How It Works

The recommendation engine uses TF-IDF (Term Frequency-Inverse Document Frequency) vectorization to convert book titles into numerical vectors. Cosine similarity is then calculated between these vectors to find books with similar titles. When a user selects a book, the system recommends 5 books with the highest similarity scores.

## Dependencies

- streamlit
- pandas
- scikit-learn
- numpy
- pickle-mixin