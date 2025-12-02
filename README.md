# Multi-Agent Data Science System

An **Agentic AI** system using CrewAI and LLaMA that automates data science workflows with specialized agents.

## Overview

This project implements a 4-agent system for end-to-end data science analysis:

- **Project Planner**: Structures the analysis plan from business requirements
- **Data Analyst**: Performs exploratory data analysis using custom tools
- **Modelling Agent**: Proposes baseline models and evaluation strategies
- **Report Writer**: Synthesizes findings into a technical report

## Features

✅ **Custom Tools**: CSV reader and data statistics calculator  
✅ **Sequential Workflow**: Agents work in logical order with context passing  
✅ **Markdown Reports**: Structured technical output ready for stakeholders  
✅ **LLaMA Integration**: Uses local/remote LLaMA models via Hugging Face  

## Quick Start

### Prerequisites
- Python 3.8+
- CrewAI, LLaMA, and dependencies (see `requirements.txt` if available)

### Usage

Edit `main.py` with your dataset:
```python
business_context = "Your problem description"
csv_path = "path/to/dataset.csv"
```

Run the analysis:
```bash
python main.py
```

The final report is saved to `report_final.md`.

## Project Structure

```
├── agents.py           # 4 specialized agents
├── tools.py            # CSV reader and data stats tools
├── crew_setup.py       # Task definitions and crew configuration
├── main.py             # Entry point
├── llama_llm.py        # LLM configuration
├── settings.py         # API keys and configuration
└── report_final.md     # Generated technical report
```

## Example Workflow

1. **Planning**: Receives business context → creates detailed analysis plan
2. **EDA**: Analyzes CSV → provides data insights and quality assessment
3. **Modelling**: Proposes baseline models → defines evaluation metrics
4. **Reporting**: Assembles all findings → generates markdown report

## Notes

- Customize agent parameters (iterations, token limits) in `agents.py`
- Add more tools in `tools.py` as needed
- Modify task descriptions in `crew_setup.py` for different problem types
