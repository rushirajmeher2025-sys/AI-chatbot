# AI Chatbot

A smart conversational chatbot that provides weather information and news updates using natural language processing.

## Features

- 🌤️ Real-time weather information for any city
- 📰 Latest news by topic or category
- 💬 Natural conversation with intent detection
- 🎯 Entity extraction (cities, topics)

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get API Keys

**Weather API (WeatherAPI.com)**
1. Go to [https://www.weatherapi.com/signup.aspx](https://www.weatherapi.com/signup.aspx)
2. Sign up for a free account
3. Copy your API key from the dashboard
4. Free tier includes 1 million calls/month

**News API (NewsAPI.org)**
1. Go to [https://newsapi.org/register](https://newsapi.org/register)
2. Sign up for a free account
3. Copy your API key
4. Free tier includes 100 requests/day

### 3. Configure Environment

Create a `.env` file in the project root:

```env
WEATHER_API_KEY=your_weatherapi_key_here
NEWS_API_KEY=your_newsapi_key_here
OPENAI_API_KEY=optional_for_future_features
```

### 4. Run the Chatbot

```bash
python main.py
```

## Usage Examples

### Weather Queries
- "weather in Mumbai"
- "is it raining in Delhi?"
- "what's the temperature in London"

### News Queries
- "tell me news" (top headlines)
- "cricket news"
- "technology news"
- "business news"
- "sports news"

### General Conversation
- "hello"
- "thanks"
- "goodbye"

## Project Structure

```
ai-chatbot/
├── chatbot/
│   ├── __init__.py
│   ├── core.py              # Main chatbot logic
│   ├── nlp_utils.py         # Intent detection & entity extraction
│   ├── api_clients.py       # Weather & News API integration
│   ├── responses.py         # Response generation
│   └── error_handling.py    # Error handling
├── data/
│   └── intents.json         # Intent definitions
├── tests/
│   ├── test_core.py
│   ├── test_nlp_utils.py
│   └── test_api_clients.py
├── main.py                  # Entry point
├── requirements.txt
├── .env                     # API keys (not in git)
└── README.md
```

## API Information

### WeatherAPI.com
- **Endpoint**: `http://api.weatherapi.com/v1/current.json`
- **Free Tier**: 1 million calls/month
- **Features**: Current weather, forecast, astronomy

### NewsAPI.org
- **Endpoint**: `https://newsapi.org/v2/top-headlines`
- **Free Tier**: 100 requests/day
- **Categories**: business, technology, sports, science, health, entertainment

## Troubleshooting

**Weather not working?**
- Verify your WeatherAPI.com key is correct
- Check you haven't exceeded free tier limits
- Make sure the city name is spelled correctly

**News not working?**
- Verify your NewsAPI.org key is correct
- Free tier has 100 requests/day limit
- Try supported categories: business, technology, sports, science, health, entertainment

**No API key errors?**
- Make sure `.env` file is in the project root
- Check there are no quotes or extra spaces around API keys
- Restart your terminal after editing `.env`

## License

MIT
