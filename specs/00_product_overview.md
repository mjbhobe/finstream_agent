# Product Overview: FinStream-Agent

## High-Level Goal
A multi-agent system that analyzes a stock portfolio by combining real-time price data with AI-driven news sentiment analysis, eventually deployed to GCP.

## Core Modules
1. **Ingestion (Lesson 2)**: Fetching prices and news.
2. **Analysis (Lesson 3)**: A LangGraph workflow to score "Buy/Hold/Sell" based on sentiment + technicals.
3. **Reporting (Lesson 4)**: Generating a PDF/Markdown memo.
4. **Deployment (Lesson 5)**: Containerization and GCP Cloud Run setup.