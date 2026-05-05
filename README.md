# DORA: AI Travel Planning Assistant

## Project Overview
DORA is an AI-powered travel planning application that converts natural language user input into destination recommendations and structured itineraries.

Users describe their ideal trip in plain text, and the system:
- interprets preferences using Natural Language Processing (NLP)
- ranks suitable destinations
- retrieves real-world locations using the Google Places API
- generates day-by-day itineraries with estimated activity costs

The project moves beyond a static dataset and uses live data to create a more realistic and scalable travel planning experience.

---

## Features
- Natural language trip input  
- Destination recommendation system  
- Dynamic query generation  
- Real-time location data via Google Places API  
- Day-by-day itinerary generation  
- Activity-level cost estimation  
- Streamlit web interface  
- Downloadable itineraries (TXT and DOCX)  

---

## Project Structure
```
travel-nlp-project/
│
├── app.py
├── main.py
├── data.csv
├── travel_nlp_results.csv
├── requirements.txt
├── README.md
│
├── src/
│   ├── places_api.py
│   ├── query_builder.py
│   ├── recommender.py
│   ├── itinerary.py
│
├── .env
```

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/MeganKaramagi/travel-nlp-project.git
cd travel-nlp-project
```

### 2. Create and Activate Virtual Environment

#### Mac / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### 5. Set Up Google Places API Key

Create a `.env` file in the root directory:

```
GOOGLE_API_KEY=your_api_key_here
```

Ensure `.env` is included in `.gitignore`.

### 6. Run the Application
```bash
streamlit run app.py
```

---

## Example Usage

**User Input**
```
I want rooftop beaches and nightlife
```

**System Output**
- Ranked destinations (e.g. Dubai, Phuket, Tulum)  
- Structured itinerary  
  - Morning, afternoon, and evening activities  
  - Real locations with ratings and reviews  
  - Estimated cost per activity  

---

## Data Description

### Initial Approach
- Small manually created dataset (`data.csv`)  
- Used to test NLP processing and recommendation logic  

### Current Approach
- Real-time data from Google Places API  
- Includes:
  - place names  
  - ratings  
  - review counts  
  - formatted addresses  

This transition improves scalability and reduces bias from hardcoded data.

---

## Limitations
- API request limits may restrict available locations  
- Cost estimates are heuristic and not real pricing  
- No flight or hotel integration  
- Recommendations depend on input quality  

---

## Expected Applications
- Travel platforms aiming to improve booking conversion rates  
- Personalized trip planning tools  
- Tourism recommendation systems  
- Travel agency customer experience tools  
- AI-powered assistant integrations  

---

## Reproducibility
```bash
git clone https://github.com/MeganKaramagi/travel-nlp-project.git
cd travel-nlp-project
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
streamlit run app.py
```

---

## Author
Megan Karamagi  
MSBA Program — University of the Pacific  