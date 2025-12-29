# Gemma & Gemini Tool Calling Tutorial

This project provides a practical guide and boilerplate for implementing Tool Calling (Function Calling) using Google's Gemma and Gemini models. It uses `uv` for lightning-fast dependency management and environment isolation.

## 🚀 Overview

Tool calling allows LLMs to interact with external systems by defining functions they can "call." This project demonstrates:

- How to define tools/functions
- How to pass these tools to Gemma and Gemini
- Handling the model's response to execute local code

## 🛠️ Prerequisites

- Git
- `uv` (Modern Python package manager)

## 📥 Getting Started

### 1. Clone the Project

```bash
git clone https://github.com/ad-dev-2111/function-calling-example-gemini-and-gemma.git
cd function-calling-example-gemini-and-gemma
```

### 2. Install Dependencies

Synchronize the project environment and install all required packages:

```bash
uv sync
```

### 3. Environment Configuration

Create a `.env` file in the root directory to store your credentials:

1. Obtain a Gemini API Key from [Google AI Studio](https://aistudio.google.com)
2. Copy the example environment file: `cp .env.example .env`
3. Open `.env` and add your key:

```env
GEMINI_API_KEY=your_api_key_here
```

## 🏃 Running the Application

Execute the main script using the `uv run` command, which automatically loads your environment variables:

```bash
uv run --env-file .env main.py
```

## 📂 Project Structure

- `main.py` - Core logic for model initialization and tool calling
- `pyproject.toml` - Dependency and project configuration
- `.env.example` - Template for environment variables

---

Created for developers exploring the intersection of local LLMs and agentic workflows.
