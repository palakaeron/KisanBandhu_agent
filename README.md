# Kisan Bandhu - Agricultural Advisory Agent

An AI-powered agricultural advisory agent for farmers in Uttarakhand, India. Get instant crop recommendations, pest management guidance, and government scheme information based on your location and crop needs.

## Features

- **AI-Powered Recommendations**: Uses Groq LLM for fast, intelligent advice
- **Multi-Modal Analysis**: Weather forecasts, soil reports, satellite imagery analysis, and crop knowledge
- **Local Knowledge Base**: RAG (Retrieval-Augmented Generation) with ICAR guidelines and best practices
- **Government Schemes**: Information on PM-KISAN, state subsidies, and agricultural programs
- **Interactive CLI**: User-friendly command-line interface for asking queries
- **Location Detection**: Auto-detect location via IP geolocation or enter manually

## Prerequisites

- Python 3.8+
- Groq API key (free tier available at [console.groq.com](https://console.groq.com))
- Internet connection

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/palakaeron/KisanBandhu_agent.git
   cd KisanBandhu_agent
   ```

2. Create a virtual environment:
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```

3. Install dependencies:
   ```bash
   pip install -r kisan_bandhu/requirements.txt
   ```

4. Set up `.env` file:
   ```bash
   cd kisan_bandhu
   ```

   Create `.env` with:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   MOCK_MODE=false
   LLM_PROVIDER=groq
   ```

5. Build the vector index (first run only):
   ```bash
   python -m kisan_bandhu.rag.build_index
   ```

## Usage

### Interactive Mode
Ask agricultural questions in real-time:

```powershell
python -m kisan_bandhu.interactive
```

Then enter:
- District name (or type `auto` for IP-based detection)
- Latitude and Longitude (or accept auto-detected values)
- Your agricultural question

Example query:
```
District: Dehradun
Latitude: 30.3165
Longitude: 78.0322
Question: Should I sow wheat now if it has been raining a lot?
```

### Run Examples
Test with pre-defined example queries:

```powershell
python -m kisan_bandhu.tests.example_queries
```

This runs three sample queries about wheat, Mandua, and potato crops.

## Project Structure

```
kisan_bandhu/
├── agent/
│   ├── orchestrator.py       # Agent creation and tool management
│   ├── prompts.py            # System prompt for the agent
│   └── how_agent_answers.txt # Explanation of agent logic
├── models/
│   └── schemas.py            # Data models and schemas
├── rag/
│   ├── build_index.py        # FAISS vector index builder
│   ├── retriever.py          # RAG retrieval logic
│   ├── knowledge_base/       # Local documents (ICAR guidelines, etc.)
│   └── faiss_index/          # Pre-built vector index
├── tools/
│   ├── weather_tool.py       # Weather forecasts
│   ├── soil_tool.py          # Soil analysis
│   ├── satellite_tool.py     # NDVI and crop stress
│   ├── crop_knowledge.py     # RAG-based knowledge retrieval
│   └── schemes_tool.py       # Government schemes
├── tests/
│   └── example_queries.py    # Example farmer queries
├── config.py                 # Configuration and .env loader
├── main.py                   # FastAPI server (optional)
├── interactive.py            # Interactive CLI
└── .env                       # API keys (not pushed to GitHub)
```

## How It Works

1. **User Input**: You provide location and agricultural query
2. **Tool Calls**: Agent calls multiple tools:
   - Weather data (forecast, alerts)
   - Soil analysis (type, moisture, nutrients)
   - Satellite data (NDVI, crop stress)
   - Knowledge retrieval (ICAR guidelines from local docs)
   - Government schemes (subsidies, programs)
3. **LLM Reasoning**: Groq LLM analyzes all data and generates recommendations
4. **Output**: Structured advice with situation, risks, recommendations, and scheme details

For detailed explanation, see `kisan_bandhu/agent/how_agent_answers.txt`.

## Configuration

### Environment Variables

- `GROQ_API_KEY`: Your Groq API key (required for live mode)
- `MOCK_MODE`: Set to `false` for real API calls, `true` for simulated responses
- `LLM_PROVIDER`: One of `groq`, `openai`, or `mock`

### Auto-Detection

If `MOCK_MODE=false`:
- Groq is used automatically if `GROQ_API_KEY` is set
- Falls back to OpenAI if Groq key is not available
- Falls back to mock mode if neither key is set

## API Keys

### Get Groq API Key (Free)
1. Visit [console.groq.com](https://console.groq.com)
2. Sign up for free
3. Create an API key
4. Add to `.env` as `GROQ_API_KEY=your_key`

### Important
- **Never commit `.env` to GitHub**
- The repo has `.gitignore` configured to exclude `kisan_bandhu/.env`

## Limitations

- **Weather data**: Currently uses mock data (not live weather API)
- **Soil data**: Mock data for demonstration (real data requires soil sensors or ICAR integration)
- **Satellite data**: Mock NDVI scores (real data requires Sentinel-2/Landsat API)
- **Location detection**: IP-based geolocation has ~20km accuracy margin

To use real data sources, replace tool implementations in `kisan_bandhu/tools/`.

## Future Improvements

- [ ] Integrate real weather APIs (OpenWeatherMap, Tomorrow.io)
- [ ] Add soil sensor integration
- [ ] Connect to Sentinel-2 satellite data
- [ ] Multi-language support (Hindi, local dialects)
- [ ] SMS/WhatsApp interface for farmers
- [ ] Mobile app
- [ ] Community feedback system

## Troubleshooting

### UnicodeEncodeError on Windows
Already fixed in the code. CLI uses UTF-8 encoding for emoji-rich output.

### No Groq response
- Verify `GROQ_API_KEY` is set in `.env`
- Check that `MOCK_MODE=false`
- Confirm internet connection

### Location detection not working
- IP geolocation may fail behind corporate firewalls
- Enter location manually instead of using `auto`

## License

MIT License - See LICENSE file for details

## Contact

For questions or contributions, open an issue on GitHub:
https://github.com/palakaeron/KisanBandhu_agent/issues

---

**Made for Indian farmers. Free, open-source agricultural advisory.**
