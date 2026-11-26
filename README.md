# AI Engineer LinkedIn Post Generator
An AI-powered LinkedIn Post Generator built using **Generative AI, LangChain, Groq LLM, and Streamlit**. This application helps users generate professional and engaging LinkedIn posts based on their preferred AI topics, post length, and language.
## Application Preview
<img src="resources/tool.png"/>

## Technical Architecture
<img src="resources/architecture.png"/>

## Project Overview
Creating professional LinkedIn content consistently can be time-consuming, especially for AI engineers and technology professionals.

This tool simplifies the content creation process by using Large Language Models (LLMs) to generate LinkedIn posts based on user preferences.

Users can select an AI-related topic, choose their preferred post length, and select a language. The application then generates a professional LinkedIn post tailored to their selections.

## Key Features

- **AI-Powered Content Generation:** Generate professional LinkedIn posts using Groq LLM.
- **Multiple AI Topics:** Choose from AI-related topics such as Deep Learning and other AI engineering concepts.
- **Customizable Post Length:** Generate short, medium, or long LinkedIn posts.
- **Multi-language Support:** Generate LinkedIn content in your preferred language.
- **Interactive Streamlit Interface:** Simple and user-friendly web application.
- **LangChain Integration:** Leverage LangChain to manage LLM interactions and prompt workflows.
  
### Customize Your LinkedIn Post
- Select AI Topic: Deep Learning
- Select Post Length: Medium
- Select Language: English
Click the **Generate** button to create your AI-powered LinkedIn post.

## Technical Architecture

The application follows a simple Generative AI workflow:

1. **User Input:** The user selects an AI topic, preferred post length, and language.
2. **Prompt Engineering:** User preferences are incorporated into a structured prompt.
3. **LLM Integration:** LangChain connects the application with the Groq LLM.
4. **Content Generation:** The LLM generates a professional LinkedIn post based on the selected preferences.
5. **Output:** The generated post is displayed in the Streamlit interface.

## Tech Stack

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Generative AI:** Large Language Models (LLMs)
- **LLM Provider:** Groq
- **Framework:** LangChain
- **Prompt Engineering:** Structured prompts for customized content generation
- **Environment Management:** Python dotenv

## Setup and Installation
Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```
Navigate to the project directory:

```bash
cd AI-Engineer-LinkedIn-Post-Generator
```
### 2. Create a Groq API Key
- Visit [Groq Console](https://console.groq.com/keys).
- Create your API key.
- Copy the generated API key.
### 3. Configure Environment Variables

Create a `.env` file in the root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Install Dependencies
Install the required Python packages:

```bash
pip install -r requirements.txt
```
### 5. Run the Streamlit Application

Start the application using:

```bash
streamlit run main.py
```
## How to Use

1. Launch the Streamlit application.
2. Select your preferred AI topic, such as Deep Learning.
3. Choose the desired post length (Short, Medium, or Long).
4. Select your preferred language.
5. Click the **Generate** button.
6. Get your AI-generated professional LinkedIn post.

## Future Improvements

- Add more AI and Machine Learning topics.
- Support additional languages.
- Introduce different LinkedIn writing styles.
- Add options to regenerate and refine generated posts.
- Add a feature to download or copy generated posts.
