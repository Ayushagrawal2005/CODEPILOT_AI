import httpx
import json
import re
from typing import Dict, Any
from app.config import settings

GITHUB_API_URL = "https://models.inference.ai.azure.com/chat/completions"

def is_mock_mode() -> bool:
    """Check if we should use mock mode (no valid API key)"""
    token = settings.GITHUB_TOKEN
    return not token or token == "your_github_token_here" or token.startswith("your_")

def extract_json_from_response(text: str) -> Dict[Any, Any]:
    """Extract JSON from AI response, handling markdown code blocks"""
    text = re.sub(r'```json\s*', '', text)
    text = re.sub(r'```\s*', '', text)
    text = text.strip()
    
    json_match = re.search(r'\{.*\}', text, re.DOTALL)
    if json_match:
        try:
            return json.loads(json_match.group())
        except json.JSONDecodeError:
            pass
    
    raise ValueError("No valid JSON found in AI response")

async def explain_code_with_ai(file_path: str, content: str) -> Dict[str, Any]:
    """Explain code using AI"""
    
    # Mock mode
    if is_mock_mode():
        print("⚠️  Using mock AI service (GITHUB_TOKEN not configured)")
        return {
            "purpose": f"This file ({file_path}) contains code for the application. Mock response - configure GITHUB_TOKEN for real AI analysis.",
            "flow": "The code executes from top to bottom, defining functions and classes that implement the core functionality.",
            "key_components": [
                "Main entry point or initialization code",
                "Core business logic functions",
                "Helper utilities and data structures",
                "Error handling and validation"
            ],
            "improvements": [
                "Add comprehensive error handling",
                "Include unit tests for all functions",
                "Add detailed documentation and comments",
                "Consider performance optimizations",
                "Implement logging for debugging"
            ]
        }
    
    system_prompt = """You are a code explanation expert. Analyze the provided code and return ONLY valid JSON.

REQUIRED JSON SCHEMA:
{
  "purpose": "string (overall purpose of the code)",
  "flow": "string (execution flow explanation)",
  "key_components": ["string (component descriptions)"],
  "improvements": ["string (suggested improvements)"]
}

Return ONLY the JSON object, no markdown, no explanations."""

    user_prompt = f"""File: {file_path}

Code:
```
{content}
```

Analyze this code and return the JSON response."""

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                GITHUB_API_URL,
                headers={
                    "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 2048,
                }
            )
            
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
            return extract_json_from_response(ai_response)
            
    except Exception as e:
        raise Exception(f"Code explanation failed: {str(e)}")

async def refactor_code_with_ai(file_path: str, content: str, project_context: Dict[str, Any]) -> Dict[str, Any]:
    """Refactor code using AI"""
    
    # Mock mode
    if is_mock_mode():
        print("⚠️  Using mock AI service (GITHUB_TOKEN not configured)")
        # Add some basic improvements to the code
        improved_content = f"""# Refactored version of {file_path}
# Mock refactoring - configure GITHUB_TOKEN for real AI refactoring

{content}

# Suggested improvements:
# - Add type hints
# - Improve error handling
# - Add documentation
# - Optimize performance
"""
        return {
            "updated_files": [
                {
                    "path": file_path,
                    "content": improved_content
                }
            ],
            "explanation": "Mock refactoring applied. The code has been formatted with suggestions for improvements. Configure GITHUB_TOKEN in Backend/.env for real AI-powered refactoring with best practices."
        }
    
    system_prompt = """You are a code refactoring expert. Refactor the code following best practices and return ONLY valid JSON.

REQUIRED JSON SCHEMA:
{
  "updated_files": [
    {
      "path": "string (file path)",
      "content": "string (refactored code)"
    }
  ],
  "explanation": "string (what was improved)"
}

Return ONLY the JSON object."""

    user_prompt = f"""File: {file_path}

Current Code:
```
{content}
```

Project Context: {json.dumps(project_context)}

Refactor this code for better quality, readability, and performance. Return the JSON response."""

    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            response = await client.post(
                GITHUB_API_URL,
                headers={
                    "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 3000,
                }
            )
            
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
            return extract_json_from_response(ai_response)
            
    except Exception as e:
        raise Exception(f"Code refactoring failed: {str(e)}")

async def generate_pitch_with_ai(project_structure: Dict[str, Any]) -> Dict[str, Any]:
    """Generate pitch from project structure"""
    
    # Mock mode
    if is_mock_mode():
        print("⚠️  Using mock AI service (GITHUB_TOKEN not configured)")
        project_name = project_structure.get("project_name", "Your Project")
        return {
            "problem_statement": f"{project_name} addresses a critical need in the market by solving real-world problems efficiently.",
            "solution_overview": "Our solution leverages modern technology to provide an intuitive, scalable platform that delivers immediate value to users.",
            "tech_stack": "Built with industry-standard technologies ensuring reliability, performance, and maintainability.",
            "architecture_summary": "Clean, modular architecture with separation of concerns, making it easy to scale and maintain.",
            "demo_flow": "1. User onboarding → 2. Core feature demonstration → 3. Results showcase → 4. Impact visualization",
            "future_scope": "Plans include AI integration, mobile apps, advanced analytics, and enterprise features.",
            "2_min_pitch_script": f"Imagine a world where [problem] is solved. That's what {project_name} does. We've built a solution that [key benefit]. Our technology stack ensures reliability and scale. In this demo, you'll see how users can [main action] in seconds. The market opportunity is significant, and we're positioned to capture it. Join us in revolutionizing [domain]. This is a mock pitch - configure GITHUB_TOKEN for AI-generated pitches."
        }
    
    system_prompt = """You are a pitch generation expert. Create a compelling pitch from the project structure and return ONLY valid JSON.

REQUIRED JSON SCHEMA:
{
  "problem_statement": "string",
  "solution_overview": "string",
  "tech_stack": "string",
  "architecture_summary": "string",
  "demo_flow": "string",
  "future_scope": "string",
  "2_min_pitch_script": "string"
}

Return ONLY the JSON object."""

    user_prompt = f"""Project Structure:
{json.dumps(project_structure, indent=2)}

Generate a compelling pitch for this project. Return the JSON response."""

    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            response = await client.post(
                GITHUB_API_URL,
                headers={
                    "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.8,
                    "max_tokens": 3000,
                }
            )
            
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
            return extract_json_from_response(ai_response)
            
    except Exception as e:
        raise Exception(f"Pitch generation failed: {str(e)}")

async def chat_with_ai(message: str, project_context: Dict[str, Any], active_file: str = None) -> str:
    """Chat with AI about the project"""
    
    # Mock mode
    if is_mock_mode():
        print("⚠️  Using mock AI service (GITHUB_TOKEN not configured)")
        return f"I understand you're asking about: '{message}'. This is a mock response. To get real AI-powered assistance, please configure your GITHUB_TOKEN in Backend/.env. I can help you with code explanations, debugging, best practices, and project guidance once the token is configured."
    
    system_prompt = """You are a helpful coding assistant. Answer questions about the project clearly and concisely.
Return ONLY valid JSON in this format:
{
  "response": "your answer here"
}"""

    context_info = f"\nProject Context: {json.dumps(project_context)}" if project_context else ""
    file_info = f"\nActive File: {active_file}" if active_file else ""
    
    user_prompt = f"""User Question: {message}{context_info}{file_info}

Provide a helpful answer. Return the JSON response."""

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                GITHUB_API_URL,
                headers={
                    "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 2048,
                }
            )
            
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
            result = extract_json_from_response(ai_response)
            return result.get("response", ai_response)
            
    except Exception as e:
        raise Exception(f"Chat failed: {str(e)}")

async def score_project_with_ai(project_structure: Dict[str, Any]) -> Dict[str, Any]:
    """Score project health"""
    
    # Mock mode
    if is_mock_mode():
        print("⚠️  Using mock AI service (GITHUB_TOKEN not configured)")
        return {
            "score": 75,
            "breakdown": {
                "tests": 60,
                "docker": 70,
                "error_handling": 75,
                "readme": 85,
                "security": 70,
                "structure": 80,
                "logging": 65,
                "env_vars": 80
            },
            "improvements": [
                "Add comprehensive unit tests to increase test coverage",
                "Implement Docker containerization for easier deployment",
                "Enhance error handling with custom exception classes",
                "Add API documentation (Swagger/OpenAPI)",
                "Implement structured logging with log levels",
                "Add security headers and input validation",
                "Set up CI/CD pipeline for automated testing",
                "Configure GITHUB_TOKEN for AI-powered detailed analysis"
            ]
        }
    
    system_prompt = """You are a project quality analyzer. Score the project based on best practices and return ONLY valid JSON.

REQUIRED JSON SCHEMA:
{
  "score": integer (0-100),
  "breakdown": {
    "tests": integer (0-15),
    "docker": integer (0-10),
    "error_handling": integer (0-12),
    "readme": integer (0-10),
    "security": integer (0-20),
    "structure": integer (0-15),
    "logging": integer (0-10),
    "env_vars": integer (0-8)
  },
  "improvements": ["string (improvement suggestions)"]
}

Return ONLY the JSON object."""

    user_prompt = f"""Project Structure:
{json.dumps(project_structure, indent=2)}

Analyze this project and score it. Return the JSON response."""

    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            response = await client.post(
                GITHUB_API_URL,
                headers={
                    "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.5,
                    "max_tokens": 2048,
                }
            )
            
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
            return extract_json_from_response(ai_response)
            
    except Exception as e:
        raise Exception(f"Project scoring failed: {str(e)}")

async def generate_demo_mode_with_ai(project_structure: Dict[str, Any]) -> Dict[str, Any]:
    """Generate demo mode presentation"""
    
    # Mock mode
    if is_mock_mode():
        print("⚠️  Using mock AI service (GITHUB_TOKEN not configured)")
        project_name = project_structure.get("project_name", "Your Project")
        return {
            "problem_explained": f"{project_name} solves a critical problem by providing an innovative solution that addresses user needs effectively.",
            "solution_explained": "Our solution combines modern technology with user-centric design to deliver a seamless experience that drives real results.",
            "component_breakdown": "The system consists of: 1) User Interface Layer - intuitive and responsive, 2) Business Logic Layer - robust and scalable, 3) Data Layer - secure and efficient, 4) Integration Layer - flexible and extensible.",
            "how_to_demo": "Start by showing the problem, then demonstrate the solution in action. Highlight key features, show the user flow, and emphasize the value proposition. End with impact metrics.",
            "judge_impression_tips": "Focus on: 1) Clear problem statement, 2) Innovative solution approach, 3) Technical execution quality, 4) Market potential, 5) Team capability. Be confident, concise, and compelling.",
            "2_min_script": f"[0:00-0:15] Hook: Imagine facing [problem]. [0:15-0:35] Problem: This affects millions, costing time and money. [0:35-1:05] Solution: {project_name} solves this with [key innovation]. [1:05-1:35] Demo: Watch how users can [main action] in seconds. [1:35-1:50] Impact: This saves [benefit] and enables [outcome]. [1:50-2:00] Close: Join us in transforming [domain]. This is a mock demo script - configure GITHUB_TOKEN for AI-generated presentations."
        }
    
    system_prompt = """You are a demo presentation expert. Create a demo walkthrough and return ONLY valid JSON.

REQUIRED JSON SCHEMA:
{
  "problem_explained": "string",
  "solution_explained": "string",
  "component_breakdown": "string",
  "how_to_demo": "string",
  "judge_impression_tips": "string",
  "2_min_script": "string"
}

Return ONLY the JSON object."""

    user_prompt = f"""Project Structure:
{json.dumps(project_structure, indent=2)}

Create a demo walkthrough for this project. Return the JSON response."""

    try:
        async with httpx.AsyncClient(timeout=90.0) as client:
            response = await client.post(
                GITHUB_API_URL,
                headers={
                    "Authorization": f"Bearer {settings.GITHUB_TOKEN}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4o",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    "temperature": 0.8,
                    "max_tokens": 3000,
                }
            )
            
            response.raise_for_status()
            data = response.json()
            ai_response = data["choices"][0]["message"]["content"]
            return extract_json_from_response(ai_response)
            
    except Exception as e:
        raise Exception(f"Demo mode generation failed: {str(e)}")
