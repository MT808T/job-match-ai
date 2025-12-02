import json
from typing import Dict, Any
from openai import OpenAI

class ResumeMatcher:
    def __init__(self, api_key: str, model_name: str = "gpt-4o"):
        """
        Initialize the OpenAI client.
        Using gpt-4o as the high-performance model.
        """
        self.client = OpenAI(api_key=api_key)
        self.model_name = model_name

    def analyze_resume(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """
        Analyzes a resume against a job description using OpenAI.
        Returns a structured dictionary with scores and feedback.
        """
        prompt = f"""
        You are an expert HR AI assistant. Your task is to evaluate a resume against a job description.

        JOB DESCRIPTION:
        {job_description}

        RESUME CONTENT:
        {resume_text}

        Please analyze the resume and provide the following in strict JSON format:
        1. "ai_match_score": Integer (0-100). How well the skills and experience match the job.
        2. "quality_score": Integer (0-100). Clarity, formatting, and professional structure of the resume.
        3. "strengths": List of strings (3-6 bullet points).
        4. "gaps": List of strings (3-6 bullet points).
        5. "red_flags": List of strings (0-3 bullet points, empty if none).

        Output ONLY valid JSON.
        """

        try:
            response = self.client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": "You are a helpful HR assistant that outputs strict JSON."},
                    {"role": "user", "content": prompt}
                ],
                response_format={"type": "json_object"}
            )
            
            text_response = response.choices[0].message.content.strip()
            data = json.loads(text_response)
            
            # Calculate final weighted score
            # Formula: 75% Match + 25% Quality
            match_score = data.get("ai_match_score", 0)
            quality_score = data.get("quality_score", 0)
            final_score = (0.75 * match_score) + (0.25 * quality_score)
            
            data["final_score"] = round(final_score, 1)
            return data

        except Exception as e:
            print(f"Error analyzing resume: {e}")
            return {
                "ai_match_score": 0,
                "quality_score": 0,
                "final_score": 0,
                "strengths": [],
                "gaps": ["Error during analysis"],
                "red_flags": [str(e)]
            }
