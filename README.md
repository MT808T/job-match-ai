# Job Match AI

A simple, professional tool to match resumes against a job description using OPENAI.

## Features
- Extracts text from PDF resumes.
- Analyzes resumes against a job description using OPENAI.
- Computes a Match Score (relevance) and Quality Score (structure/clarity).
- Generates a final weighted score.
- Outputs a sorted table in the terminal and a detailed CSV report.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **API Key**:
    -   Create a `.env` file in the root directory.
    -   Add your OPENAI API key: `OPENAI_API_KEY=your_api_key_here`

3.  **Prepare Data**:
    -   Place your job description text in `data/job_description.txt`.
    -   Place PDF resumes in `data/resumes/`.

## Usage

Run the main script:

```bash
python main.py
```

## Output
- **Terminal**: A ranked table of candidates.
- **CSV**: `output/results.csv` with detailed analysis (strengths, gaps, red flags).

## Limitations
- Designed for small batches of resumes.
- Requires a valid OPENAI API key.
