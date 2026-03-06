# PathForge - AI Learning Path Navigator

An AI-powered learning platform that helps users create personalized learning paths, track progress, and discover resources.

## Features

- 🤖 **AI Learning Path Generator** - Uses OpenAI GPT-3.5 to create customized learning paths
- 🧠 **Skill Assessment Quiz** - Interactive quiz to evaluate current skill levels
- 📚 **Resource Aggregator** - Curated learning resources for various skills
- 📊 **Progress Tracking** - Monitor learning progress with visual indicators
- 💡 **Smart Recommendations** - AI-powered suggestions based on user profile
- 👤 **User Profiles** - Personalized learning preferences and goals

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **AI**: OpenAI GPT-3.5-turbo
- **Styling**: Modern metallic theme with animations

## Project Structure

```
pathforge/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   └── main.py          # FastAPI application
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── index.html           # Main HTML file
│   ├── styles.css           # CSS styles
│   └── script.js            # JavaScript functionality
└── server.py                # HTTP server for frontend
```

## Setup Instructions

### Prerequisites

- Python 3.11 or higher
- OpenAI API key (optional - falls back to static content)

### 1. Clone/Download the Project

Place the project files in a directory of your choice.

### 2. Set up Python Virtual Environment

```bash
# Navigate to the backend directory
cd pathforge/backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
# source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn pydantic openai
```

### 4. Configure OpenAI API Key (Optional)

Create a `.env` file in the backend directory:

```
OPENAI_API_KEY=your_openai_api_key_here
```

If no API key is provided, the system will use static fallback content.

### 5. Start the Backend Server

```bash
# From the backend directory with virtual environment activated
python main.py
```

The backend will start on `http://127.0.0.1:8001`

### 6. Start the Frontend Server

Open a new terminal and navigate to the project root:

```bash
# From the project root directory
python server.py
```

The frontend will be available at `http://localhost:8000`

## Usage

1. **Set Your Profile**: Start by setting your learning goals and preferences
2. **Take the Quiz**: Assess your current skill level with the interactive quiz
3. **Generate Learning Paths**: Use AI to create personalized learning paths
4. **Explore Resources**: Discover curated learning materials
5. **Track Progress**: Monitor your learning journey
6. **Get Recommendations**: Receive smart suggestions based on your profile

## API Endpoints

- `GET /get-profile` - Get user profile
- `POST /set-profile` - Set user profile
- `GET /get-quiz` - Get skill assessment quiz
- `POST /submit-quiz` - Submit quiz answers
- `GET /get-resources?skill={skill}` - Get learning resources
- `POST /generate-roadmap` - Generate AI learning path
- `GET /get-progress` - Get learning progress
- `POST /update-progress` - Update progress
- `GET /get-recommendations` - Get smart recommendations

## Development

### Running in Development Mode

Both servers support hot reloading. Make changes to the code and refresh your browser.

### Adding New Features

1. Add new endpoints to `backend/app/main.py`
2. Update the frontend JavaScript in `frontend/script.js`
3. Add corresponding HTML elements in `frontend/index.html`
4. Update styles in `frontend/styles.css`

## Troubleshooting

### Backend Server Issues
- Ensure Python virtual environment is activated
- Check that all dependencies are installed
- Verify OpenAI API key is valid (if using AI features)

### Frontend Server Issues
- Ensure backend server is running on port 8001
- Check that you're accessing the correct URL
- Clear browser cache if styles aren't loading

### Common Errors
- **CORS errors**: Make sure both servers are running
- **API connection failed**: Check backend server status
- **OpenAI errors**: Verify API key or use static fallback

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

---

**Built with ❤️ using FastAPI and modern web technologies**