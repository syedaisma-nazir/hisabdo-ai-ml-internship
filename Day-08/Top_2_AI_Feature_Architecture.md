# Top 2 AI Features – Technical Architecture

## Feature 1: AI Financial Assistant

### Objective

The AI Financial Assistant will allow users to ask questions about their financial information using natural language.

### Example

User:

"How much did I spend on food this month?"

The system retrieves the user's relevant financial records and generates an understandable response.

### Architecture

```text
User
  |
  v
HisabDo Website / Web App / Mobile App
  |
  v
API / Backend
  |
  v
Authentication & User Data
  |
  v
Financial Database
  |
  v
AI Service / RAG Layer
  |
  v
LLM / AI Model
  |
  v
Generated Response
  |
  v
HisabDo Application
  |
  v
User