# Health App Name Generator 🏥

A Streamlit web application that generates creative and catchy names for health-focused mobile applications along with suggested activities using OpenAI's language models and LangChain.

## Features

- **Interactive Web Interface**: Built with Streamlit for an intuitive user experience
- **Health Specialty Selection**: Choose from various health specialties including:
  - Foot Health
  - Mental Wellness
  - Nutrition
  - Cardio Fitness
  - Yoga
- **AI-Powered Name Generation**: Uses OpenAI's GPT models to create unique app names
- **Activity Suggestions**: Automatically generates relevant activities for each app concept
- **LangChain Integration**: Leverages LangChain for efficient prompt management and chaining

## Project Structure

```
HealthAppNameGenerator/
├── main.py                 # Streamlit web application entry point
├── langchain_helper.py     # Core logic for AI-powered name and activity generation
├── README.md              # Project documentation
└── __pycache__/           # Python bytecode cache
```

## Installation

1. **Clone or download** this project to your local machine

2. **Install dependencies**:
   ```bash
   pip install streamlit langchain-openai python-dotenv langchain-core
   ```

3. **Set up environment variables**:
   Create a `.env` file in the project root with your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Usage

1. **Start the application**:
   ```bash
   streamlit run main.py
   ```

2. **Open your browser** and navigate to the provided local URL (typically `http://localhost:8501`)

3. **Select a health specialty** from the sidebar dropdown menu

4. **View results**: The app will automatically generate:
   - A unique and catchy app name
   - A list of relevant activities for that app concept

## How It Works

### Core Components

1. **main.py**: 
   - Creates the Streamlit user interface
   - Handles user input through sidebar selection
   - Displays generated app names and activities

2. **langchain_helper.py**:
   - Implements LangChain prompt templates and chains
   - Manages OpenAI API interactions
   - Contains the core logic for generating app names and activities

### AI Processing Flow

1. **Prompt Creation**: Uses LangChain's `PromptTemplate` to structure requests
2. **Chain Execution**: 
   - First chain generates a unique app name based on the selected specialty
   - Second chain creates activity suggestions using the generated app name
3. **Response Processing**: Parses and formats the AI responses for display

## Technical Details

- **Framework**: Streamlit for web interface
- **AI Integration**: OpenAI GPT models via LangChain
- **Language**: Python 3.x
- **Key Dependencies**:
  - `streamlit`: Web application framework
  - `langchain-openai`: OpenAI integration for LangChain
  - `langchain-core`: Core LangChain functionality
  - `python-dotenv`: Environment variable management

## Configuration

The application uses the following configurable parameters:

- **Temperature**: Set to 0.7 for creative but consistent outputs
- **Model**: Uses OpenAI's default model (configurable in `langchain_helper.py`)
- **Prompt Templates**: Customizable templates for name and activity generation

## Example Output

**Specialty**: Mental Wellness  
**Generated App Name**: MindfulMoments  
**Activities**:
- Daily meditation sessions
- Breathing exercises
- Mood tracking
- Stress management techniques
- Gratitude journaling

## Troubleshooting

- **API Key Issues**: Ensure your OpenAI API key is correctly set in the `.env` file
- **Module Import Errors**: Verify all dependencies are installed with the correct versions
- **Streamlit Issues**: Make sure you're running the command from the correct directory

## Future Enhancements

- Add more health specialties
- Implement user feedback system
- Save and export generated app concepts
- Add visual mockups for generated apps
- Include market research suggestions

## License

This project is for educational and demonstration purposes.