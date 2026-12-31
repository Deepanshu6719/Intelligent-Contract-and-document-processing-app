# Intelligent Contract & Document Processing Platform

## Project Overview

The Intelligent Contract & Document Processing Platform is designed to
read contracts, extract important information with supporting evidence,
compare contract versions, and generate company-wide analytics.

The platform will help contract analysts, procurement specialists,
legal reviewers, business owners, and administrators manage contract
information efficiently.

## Problem Statement

Companies often manage hundreds or thousands of contracts manually.

Important information such as payment terms, renewal dates, termination
notice periods, and liability conditions can be difficult to locate.

Manual contract processing can lead to

- Missed renewal deadlines
- Incorrect extraction of contract terms
- Difficulty comparing contract versions
- Inconsistent contract reviews
- Time-consuming reporting

This platform aims to address these problems by converting contract
documents into structured, traceable information.

## Main Features

The platform will be developed in stages.

### Stage 0 — Project Foundation

- Fictional contract samples
- Numbered clause-counting function
- Automated Python tests
- Contract template generation
- GitHub Actions workflow for automated testing
- Project setup documentation

### Stage 1 — Python Document Processing

- Read TXT, PDF, and DOCX contracts
- Identify and separate contract clauses
- Extract dates, amounts, and notice periods
- Preserve supporting text and source locations
- Identify defined terms
- Compare contract versions
- Process supported amendments

### Stage 2 — FastAPI and Database Integration

- Create and manage contract records
- Upload contract documents
- Store extracted information and evidence
- Retrieve contract details through APIs
- Track processing jobs
- Record human review decisions

### Stage 3 — PySpark Analytics

- Generate renewal calendars
- Identify potentially missing contract terms
- Analyze clause statistics
- Identify possible duplicate contracts
- Report applicable contract terms

### Future Stages

- GenAI-assisted extraction
- Retrieval-Augmented Generation (RAG)
- Agent-based review workflows
- Model Context Protocol (MCP)
- Model evaluation and optimization

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Core application logic | In use |
| pathlib | File reading and writing | In use |
| Regular expressions | Numbered clause detection | In use |
| pytest | Automated testing | In use |
| Git | Version control | In use |
| GitHub Actions | Automated test execution | Configured, verification pending |
| FastAPI | API development | Planned |
| PostgreSQL | Database storage | Planned |
| PySpark | Batch analytics | Planned |

## Project Structure

```text
Intelligent-Contract-and-document-processing-app/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
├── database/
├── docs/
├── extract/
├── reader/
│   ├── __init__.py
│   ├── clause_counter.py
│   └── text_reader.py
│
├── data/
│   ├── samples/
│   │   └── sample_nda.txt
│   └── templates/
│       └── nda_template.txt
│
├── data_generation/
│   ├── __init__.py
│   └── generate_contract.py
│
├── spark_jobs/
├── tests/
│   └── test_clause_counter.py
│
├── ui/
├── versions/
├── practice_generate.py
├── pyproject.toml
├── .gitignore
└── README.md
```

Some directories are reserved for future development.

## Architecture Overview

The current Stage 0 functionality follows these flows.

### Clause Counting

```text
Sample NDA
    |
    v
Text Reader
    |
    v
Clause Counter
    |
    v
Clause Count
```

### Contract Generation

```text
NDA Template + Contract Values
              |
              v
      Contract Generator
              |
              v
        Generated NDA
```

## Prerequisites

- Python 3.11 or newer
- Git
- Internet access to install development dependencies

## Local Setup

### 1. Clone the Repository

Copy the repository URL from GitHub and clone the repository.

```bash
git clone <repository-url>
cd Intelligent-Contract-and-document-processing-app
```

Replace `<repository-url>` with the repository's actual clone URL.

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

On Linux or macOS

```bash
source .venv/bin/activate
```

On Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Development Dependencies

```bash
python -m pip install pytest
```

### 5. Verify Python

```bash
python --version
```

## Run the Contract Generator

From the project root, run

```bash
python practice_generate.py
```

The generator reads the NDA template, fills its placeholders with
fictional contract values, and saves the generated contract.

The output file is

```text
data/generated/nda_delta_orion.txt
```

Running the generator again may replace the existing generated file.

## Run Automated Tests

From the project root, run

```bash
python -m pytest -v
```

The current tests verify that

- Two numbered clauses produce a count of two.
- Empty text produces a count of zero.
- The sample NDA contains six numbered clauses.

Expected result

```text
3 passed
```

## Continuous Integration

The GitHub Actions workflow is located at

```text
.github/workflows/ci.yml
```

The workflow is intended to run automated tests when changes are
pushed to GitHub or a pull request is opened or updated.

The workflow prepares Python, installs pytest, and runs the tests.

## Development Roadmap

| Stage | Focus | Status |
|---|---|---|
| 0 | Git, project setup, tests, templates, CI | In progress |
| 1 | Python document processing | Planned |
| 2 | FastAPI and database integration | Planned |
| 3 | PySpark analytics | Planned |
| 4 | GenAI fundamentals | Deferred |
| 5 | RAG | Deferred |
| 6 | Agents and MCP | Deferred |
| 7 | Fine-tuning and optimization | Deferred |

## Current Status

Stage 0 — Project Foundation

### Completed Locally

- Project structure and Python environment
- Fictional six-clause NDA
- Clause-counting function
- Three passing automated tests
- NDA template and contract generator

### In Progress

- GitHub Actions verification
- README and fresh setup verification
- Final Stage 0 review and merge

### Next Stage

Stage 1 will focus on building and testing the Python document-processing
engine.

## Development Workflow

1. Select a GitHub issue.
2. Create a development branch.
3. Implement the required functionality.
4. Run automated tests.
5. Commit the changes.
6. Push the branch to GitHub.
7. Open a pull request.
8. Review the changes and GitHub Actions results.
9. Merge the pull request when the work is complete.

## Sample Data

All sample contracts used in this project are fictional and intended
for development and testing.

## Disclaimer

This is not legal advice.

The platform is intended to support document processing and human
review. Final legal decisions remain with qualified human reviewers.