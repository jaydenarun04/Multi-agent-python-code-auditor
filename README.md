#  Multi-Agent Python Code Auditor using MCP

An AI-powered Python Code Auditor built using a Multi-Agent architecture and Model Context Protocol (MCP). The system analyzes Python source code for security, code quality, and complexity, and generates a consolidated audit report using multiple specialized AI agents.

---

##  Features

-  Security Analysis
- Code Quality Analysis
- Complexity Analysis
- AI-generated Final Summary
- MCP Client-Server Communication
- JSON Report Generation

---

## Tech Stack

- Python
- Google Gemini API
- Model Context Protocol (MCP)
- Abstract Syntax Tree (AST)

---

# Project Workflow

The auditor follows this pipeline:

```
Python File
      │
      ▼
File Reader
      │
      ▼
AST Parser
      │
      ▼
Orchestrator
      │
      ▼
MCP Client
      │
      ▼
MCP Server
      │
      ▼
Security Tool
Quality Tool
Complexity Tool
Summary Tool
      │
      ▼
Gemini API
      │
      ▼
Audit Reports
      │
      ▼
JSON Report
```

---

# Project Structure

```
python_2/
│
├── analyser/
├── benchmarking/
├── mcp_local/
├── results/
├── sample_code/
├── tools/
├── utils/
│
├── main.py
├── orchestrator.py
├── README.md
└── requirements.txt
```

---

# Workflow Demonstration

## 1️⃣ Loading Source Code & AST Parsing

![Workflow](assets/workflow.png)

---

## 2️⃣ Security, Quality & Complexity Analysis

![Analysis](assets/analysis.png)

---

## 3️⃣ AI Generated Audit Summary

![Summary](assets/summary.png)

---

## 4️⃣ Final Recommendations

![Recommendations](assets/recommendations.png)

---

# How it Works

### Step 1

The File Reader loads the Python source code.

### Step 2

The AST Parser converts the code into an Abstract Syntax Tree (AST) summary containing information such as:

- Functions
- Classes
- Imports
- Loops
- If Statements
- Try Blocks

### Step 3

The Orchestrator determines which MCP tools should be executed.

### Step 4

The MCP Client sends requests to the MCP Server.

### Step 5

The MCP Server invokes the required tools.

### Step 6

Each tool uses a dedicated AI Agent with a specialized prompt:

- Security Agent
- Quality Agent
- Complexity Agent
- Summary Agent

### Step 7

Each AI Agent queries the Gemini API and returns its analysis.

### Step 8

The Summary Agent combines all reports into a final audit report.

### Step 9

Reports are displayed in the terminal and saved as JSON files.

---

# Output

The project generates:

- Security Report
- Quality Report
- Complexity Report
- Final AI Summary
- JSON Report

Example:

```
Security Score : 100
Quality Score : 90
Average Complexity : 1.0

Report saved successfully.
```

---

# Results

Generated reports are automatically saved inside:

```
results/
```

Each execution produces:

- good_report.json
- medium_report.json
- bad_report.json

---

# Future Improvements

- Dynamic AI-based orchestration
- Support for additional programming languages
- Integration with GitHub Actions
- Web Dashboard
- Automated Pull Request Reviews

---


