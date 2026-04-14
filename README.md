
# Travel NLP Project

## Project overview
This project is a starter Natural Language Processing pipeline for a travel recommendation system. A user provides travel preference text, the program processes the text using NLP, and the system returns destination recommendations.

## Project files
- `main.py` runs the project
- `data.csv` contains sample travel preference text
- `requirements.txt` lists the required Python libraries
- `travel_nlp_results.csv` is created after the script runs

## Setup instructions
### 1. Clone the repository
```bash
git clone https://github.com/MeganKaramagi/travel-nlp-project.git
```

### 2. Move into the project folder
```bash
cd travel-nlp-project
```

### 3. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```



### 4. Install the required libraries
```bash
pip install -r requirements.txt
```

### 5. Download the spaCy English model
```bash
python -m spacy download en_core_web_sm
```

### 6. Run the project
```bash
python main.py
```

## Expected output
The script reads the text in `data.csv`, performs tokenization, lemmatization, POS tagging, and named entity recognition, then prints destination recommendations and saves the results into `travel_nlp_results.csv`.

## Milestone 1 deliverable
This milestone demonstrates a working NLP pipeline that:
- reads travel preference text
- extracts basic language features
- applies simple recommendation logic
- saves a reproducible output file

## Future work
A future version of this project can use scraped travel platform data, similarity matching, clustering, and trip cost estimation.