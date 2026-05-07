# 🎬 YouTube Sentiment Analyzer

A modern, high-performance web application that analyzes the emotional pulse of YouTube videos by processing comment sections using Natural Language Processing (NLP).

![App Screenshot](https://via.placeholder.com/800x450?text=YouTube+Sentiment+Analyzer+Dashboard)

## ✨ Features

- **Real-time Analysis**: Fetch and analyze up to 1000 comments per video.
- **NLP Powered**: Uses NLTK's VADER sentiment analysis for accurate emotional classification.
- **Beautiful Dashboard**: A premium, dark-themed UI built with Streamlit and Plotly.
- **Interactive Visualizations**: View sentiment distribution via Pie charts and Bar graphs.
- **Detailed Insights**: Scroll through analyzed comments with sentiment badges.

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: Streamlit
- **Sentiment Analysis**: NLTK (VADER)
- **Data Visualization**: Plotly
- **API Integration**: YouTube Data API v3

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.9+
- A YouTube Data API Key (Get it from the [Google Cloud Console](https://console.cloud.google.com/))

### 2. Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/youtube-nlp-sentiment.git
   cd youtube-nlp-sentiment
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   - Copy `.env.example` to `.env`
   - Add your YouTube API Key:
     ```env
     YOUTUBE_API_KEY=your_actual_key_here
     ```

### 3. Running the App

You can use the provided batch script (Windows) or run the services manually:

#### Using Batch Script:
```bash
run.bat
```

#### Manually:
1. Start the Backend:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
2. Start the Frontend:
   ```bash
   streamlit run frontend/streamlit_app.py
   ```

## 📝 License

This project is licensed under the MIT License.
