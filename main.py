import os
import csv
import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table
from rich import print as rprint

from utils import extract_text_from_pdf, read_text_file, get_pdf_files
from matcher import ResumeMatcher

# Configuration
JOB_DESC_PATH = "data/job_description.txt"
RESUMES_DIR = "data/resumes"
OUTPUT_CSV = "output/results.csv"

def main():
    # 1. Setup
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    console = Console()
    console.print("[bold blue]Job Match AI[/bold blue] - Initializing...", style="blue")

    if not api_key:
        console.print("[bold red]Error:[/bold red] OPENAI_API_KEY not found in .env file.")
        sys.exit(1)

    # 2. Read Job Description
    console.print(f"Reading job description from [yellow]{JOB_DESC_PATH}[/yellow]...")
    job_desc = read_text_file(JOB_DESC_PATH)
    if not job_desc:
        console.print(f"[bold red]Error:[/bold red] Could not read {JOB_DESC_PATH}. Please make sure the file exists and is not empty.")
        sys.exit(1)

    # 3. Find Resumes
    pdf_files = get_pdf_files(RESUMES_DIR)
    if not pdf_files:
        console.print(f"[bold red]Error:[/bold red] No PDF files found in {RESUMES_DIR}.")
        sys.exit(1)
    
    console.print(f"Found [green]{len(pdf_files)}[/green] resumes. Starting analysis...")

    # 4. Initialize Matcher
    matcher = ResumeMatcher(api_key=api_key)
    results = []

    # 5. Process Resumes
    for i, pdf_path in enumerate(pdf_files, 1):
        filename = os.path.basename(pdf_path)
        console.print(f"[{i}/{len(pdf_files)}] Analyzing [cyan]{filename}[/cyan]...")
        
        # Extract text
        resume_text = extract_text_from_pdf(pdf_path)
        if not resume_text:
            console.print(f"  [red]Skipping {filename} (empty or unreadable)[/red]")
            continue

        # Analyze
        analysis = matcher.analyze_resume(resume_text, job_desc)
        
        # Store result
        result_entry = {
            "filename": filename,
            "final_score": analysis.get("final_score", 0),
            "match_score": analysis.get("ai_match_score", 0),
            "quality_score": analysis.get("quality_score", 0),
            "strengths": "; ".join(analysis.get("strengths", [])),
            "gaps": "; ".join(analysis.get("gaps", [])),
            "red_flags": "; ".join(analysis.get("red_flags", []))
        }
        results.append(result_entry)

    # 6. Sort Results
    results.sort(key=lambda x: x["final_score"], reverse=True)

    # 7. Display Table
    table = Table(title="Candidate Rankings")
    table.add_column("Rank", justify="center", style="cyan", no_wrap=True)
    table.add_column("Candidate", style="magenta")
    table.add_column("Final Score", justify="right", style="green")
    table.add_column("Match", justify="right")
    table.add_column("Quality", justify="right")
    table.add_column("Top Strength", style="italic")

    for rank, res in enumerate(results, 1):
        # Get first strength for display
        first_strength = res["strengths"].split("; ")[0] if res["strengths"] else "-"
        if len(first_strength) > 50:
            first_strength = first_strength[:47] + "..."

        table.add_row(
            str(rank),
            res["filename"],
            f"{res['final_score']}",
            f"{res['match_score']}",
            f"{res['quality_score']}",
            first_strength
        )

    console.print("\n")
    console.print(table)

    # 8. Save CSV
    try:
        with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ["filename", "final_score", "match_score", "quality_score", "strengths", "gaps", "red_flags"]
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for res in results:
                writer.writerow(res)
        console.print(f"\n[bold green]Success![/bold green] Detailed results saved to [yellow]{OUTPUT_CSV}[/yellow]")
    except Exception as e:
        console.print(f"[bold red]Error saving CSV:[/bold red] {e}")

if __name__ == "__main__":
    main()
