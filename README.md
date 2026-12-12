# Semantic book recommender

Describe the kind of book you want in plain words and get recommendations that match its meaning, not just its keywords. Results can be filtered by category and sorted by emotional tone.

Everything runs locally with free models. No paid API key is needed.

## How it works

1. **Data cleaning:** starts from about 6,800 books and keeps the 5,197 that have the key fields and a description of at least 25 words.
2. **Vector search:** each description is embedded with `sentence-transformers/all-MiniLM-L6-v2` and stored in Chroma.
3. **Fiction or nonfiction:** the largest existing categories are mapped to simple ones, and `facebook/bart-large-mnli` (zero-shot) fills in the rest.
4. **Emotion analysis:** `j-hartmann/emotion-english-distilroberta-base` scores each sentence, and each book keeps the highest score per emotion.
5. **Dashboard:** a Gradio web page for searching, filtering and browsing covers.

## Result

On 600 books with a known category (300 fiction, 300 nonfiction), the zero-shot classifier was correct **77.8%** of the time. Random guessing would score about 50%. This means a fair share of the predicted categories are wrong.

The search and emotion steps have not been formally evaluated.

## Run it

Developed with Python 3.13 on an Apple silicon Mac.

```bash
python -m venv .venv
```

```bash
source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

Then open `book-recommender-guide.ipynb`, choose the `.venv` kernel and run the cells from the top. The dataset and models download on first use (about 2 GB). The last cell starts the dashboard and prints its local address.

A Hugging Face token is optional. To use one, add `HF_TOKEN=your-token` to `.venv/.env`.

## Files

| File | Contents |
| --- | --- |
| `book-recommender-guide.ipynb` | The full pipeline with an explanation of each step |
| `data-exploration.ipynb` | Exploration notebook written while following the tutorial |
| `data-exploration.py` | First data loading script |
| `issue-matcher/` | A follow-on project that matches new contributors to open GitHub issues (work in progress) |

## Data and credits

- Dataset: [7k Books with Metadata](https://www.kaggle.com/datasets/dylanjcastillo/7k-books-with-metadata) on Kaggle. The data is not included in this repository; the notebook downloads it.
- Based on the tutorial: **ADD THE VIDEO TITLE, AUTHOR AND LINK HERE**
