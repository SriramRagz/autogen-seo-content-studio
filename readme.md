# AutoGen SEO Content Studio

An AI-powered SEO content creation application built using Microsoft AutoGen, OpenAI, Serper.dev and Streamlit.

The application uses four specialised AI agents working sequentially to research a topic, generate an article, optimise the content for SEO, and review the final output.

## Project Overview

Creating SEO-friendly content involves research, content development, keyword optimisation and quality review. Performing these activities manually can be time-consuming.

This project demonstrates how multiple AI agents can collaborate through an automated workflow to simplify the SEO content creation process.

## Key Features

- Topic-based content generation
- Live web research using Serper.dev
- AI-powered article writing
- SEO content optimisation
- Automated content quality review
- Automatic revision cycle based on reviewer feedback
- Publishing readiness decision
- Streamlit-based user interface
- Downloadable content reports

## Multi-Agent Architecture

The application uses four specialised agents:

### 1. Research Agent
- Searches the web for relevant information.
- Collects research findings and source references.
- Identifies relevant keywords and search intent.

### 2. Content Writer
- Uses the research findings to generate an article.
- Creates structured content with headings and sections.
- Generates SEO title and meta description.

### 3. SEO Optimiser
- Improves keyword placement and content structure.
- Enhances readability and SEO relevance.
- Refines headings, metadata and article presentation.

### 4. Content Reviewer
- Reviews the optimised article.
- Identifies content quality issues.
- Provides feedback and a publishing decision.
- Supports automatic revision when improvements are required.

## Workflow

1. User enters a topic through the Streamlit application.
2. Research Agent gathers relevant web information.
3. Content Writer generates the initial article.
4. SEO Optimiser improves the article.
5. Content Reviewer evaluates the content.
6. If revisions are required, the workflow sends the content through an automatic revision cycle.
7. The final reviewed content and report are generated.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Microsoft AutoGen | Multi-agent orchestration |
| OpenAI | AI language model |
| Serper.dev | Web search and research |
| Streamlit | User interface |
| Requests | API communication |
| Python-dotenv | Environment configuration |

## Project Structure

```text
SEO_Content_Agent/
│
├── agents/
│   ├── research_agent.py
│   ├── content_writer.py
│   ├── seo_optimizer.py
│   └── content_reviewer.py
│
├── outputs/
│
├── tools/
│
├── app.py
├── main.py
├── research_agent.py
│
├── test_content_writer.py
├── test_research_agent.py
├── test_seo_workflow.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SriramRagz/autogen-seo-content-studio.git
cd autogen-seo-content-studio
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it on macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the following variables:

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o-mini
SERPER_API_KEY=your_serper_api_key
```

Replace the placeholder values with your own API credentials.

**Important:** Never upload your `.env` file or API credentials to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## Running the Application

1. Launch the Streamlit application.
2. Enter a topic for SEO content generation.
3. Click the Generate button.
4. Monitor the four specialised agents.
5. Review the final publishing decision.
6. View and download the generated report.

## Output

Generated reports are saved in the project's `outputs/` directory.

The report includes research findings, initial content, SEO-optimised content, revision history and final reviewed content.

## Learning Outcomes

Through this project, the following concepts were explored:

- Multi-agent AI architecture
- Microsoft AutoGen framework
- Sequential agent collaboration
- Tool integration with external APIs
- Web research using Serper.dev
- Prompt engineering and agent instructions
- AI-powered content generation
- Automated quality review and revision
- Streamlit application development
- Python project organisation and GitHub version control

## Author

**Sriram Raghu**

GitHub: https://github.com/SriramRagz

## Project Repository

https://github.com/SriramRagz/autogen-seo-content-studio
