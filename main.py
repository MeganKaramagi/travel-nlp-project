import pandas as pd
import spacy
from pathlib import Path


def load_data(csv_path: str = "data.csv") -> pd.DataFrame:
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Could not find {csv_path}. Make sure the file is in the project folder.")
    df = pd.read_csv(path)
    if "text" not in df.columns:
        raise ValueError("The input CSV must contain a column named 'text'.")
    return df


def load_model(model_name: str = "en_core_web_sm"):
    try:
        return spacy.load(model_name)
    except OSError as exc:
        raise OSError(
            "spaCy model not found. Run: python -m spacy download en_core_web_sm"
        ) from exc


def process_text(nlp, text: str):
    doc = nlp(str(text))
    tokens = [token.text for token in doc]
    lemmas = [token.lemma_ for token in doc if not token.is_space]
    pos_tags = [token.pos_ for token in doc if not token.is_space]
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return tokens, lemmas, pos_tags, entities


def recommend(text: str) -> str:
    text = str(text).lower()

    if any(word in text for word in ["beach", "relax", "vacation", "island"]):
        return "Bali, Maldives, Phuket"
    if any(word in text for word in ["adventure", "hiking", "mountain", "outdoor"]):
        return "Peru, Nepal, Costa Rica"
    if any(word in text for word in ["luxury", "shopping", "fine dining", "upscale"]):
        return "Paris, Dubai, Milan"
    if any(word in text for word in ["culture", "cultural", "museum", "temple", "history"]):
        return "Japan, Rome, Kyoto"
    if any(word in text for word in ["cheap", "budget", "affordable"]):
        return "Mexico, Thailand, Portugal"
    if any(word in text for word in ["family", "kids", "children"]):
        return "Orlando, San Diego, Singapore"
    if any(word in text for word in ["romantic", "honeymoon"]):
        return "Santorini, Bali, Paris"

    return "Mexico, Thailand, Spain"


def main():
    nlp = load_model()
    df = load_data()

    results = df["text"].apply(lambda x: process_text(nlp, x))
    df[["tokens", "lemmas", "pos_tags", "entities"]] = pd.DataFrame(results.tolist(), index=df.index)
    df["recommendation"] = df["text"].apply(recommend)

    output_cols = ["text", "entities", "recommendation"]
    print("\nTravel Recommendation Results\n")
    print(df[output_cols].to_string(index=False))

    df.to_csv("travel_nlp_results.csv", index=False)
    print("\nSaved output file: travel_nlp_results.csv")


if __name__ == "__main__":
    main()
