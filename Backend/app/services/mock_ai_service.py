"""
Mock AI service for development/testing without requiring API keys
"""
import asyncio
from typing import Dict, Any
from app.schemas.ai_schema import ProjectResponse, FileModel

async def mock_build_project(prompt: str, language: str, project_type: str) -> ProjectResponse:
    """
    Generate a mock project structure for testing
    """
    # Simulate API delay
    await asyncio.sleep(1)
    
    project_name = f"{language.lower()}_{project_type.lower()}_app"
    
    # Generate appropriate files based on language and type
    files = []
    dependencies = []
    run_commands = []
    setup_instructions = []
    
    if language.lower() == "python":
        files = [
            FileModel(
                path="main.py",
                content=f'''"""
{prompt}
"""

def main():
    print("Hello from {project_name}!")
    print("This is a mock project for testing.")
    
if __name__ == "__main__":
    main()
''',
                language="python"
            ),
            FileModel(
                path="requirements.txt",
                content="# Add your dependencies here\n",
                language="text"
            ),
            FileModel(
                path="README.md",
                content=f'''# {project_name}

{prompt}

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the application: `python main.py`

## Description

This is a mock project generated for testing purposes.
''',
                language="markdown"
            ),
            FileModel(
                path=".gitignore",
                content='''__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.env
''',
                language="text"
            )
        ]
        dependencies = ["requests", "python-dotenv"]
        run_commands = ["python main.py"]
        setup_instructions = [
            "Create a virtual environment: python -m venv venv",
            "Activate virtual environment: venv\\Scripts\\activate (Windows) or source venv/bin/activate (Mac/Linux)",
            "Install dependencies: pip install -r requirements.txt",
            "Run the application: python main.py"
        ]
    
    elif language.lower() in ["javascript", "typescript"]:
        is_ts = language.lower() == "typescript"
        ext = "ts" if is_ts else "js"
        
        files = [
            FileModel(
                path=f"index.{ext}",
                content=f'''/**
 * {prompt}
 */

console.log("Hello from {project_name}!");
console.log("This is a mock project for testing.");

export {{}};
''',
                language=language.lower()
            ),
            FileModel(
                path="package.json",
                content=f'''{{
  "name": "{project_name}",
  "version": "1.0.0",
  "description": "{prompt}",
  "main": "index.{ext}",
  "scripts": {{
    "start": "node index.{ext}",
    "dev": "nodemon index.{ext}"
  }},
  "keywords": [],
  "author": "",
  "license": "ISC"
}}
''',
                language="json"
            ),
            FileModel(
                path="README.md",
                content=f'''# {project_name}

{prompt}

## Setup

1. Install dependencies: `npm install`
2. Run the application: `npm start`

## Description

This is a mock project generated for testing purposes.
''',
                language="markdown"
            ),
            FileModel(
                path=".gitignore",
                content='''node_modules/
.env
dist/
build/
*.log
''',
                language="text"
            )
        ]
        
        if is_ts:
            files.append(FileModel(
                path="tsconfig.json",
                content='''{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "outDir": "./dist",
    "rootDir": "./",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true
  }
}
''',
                language="json"
            ))
            dependencies = ["typescript", "@types/node"]
        else:
            dependencies = ["express", "dotenv"]
        
        run_commands = ["npm install", "npm start"]
        setup_instructions = [
            "Install Node.js (v16 or higher)",
            "Install dependencies: npm install",
            "Run the application: npm start"
        ]
    
    elif language.lower() == "html":
        files = [
            FileModel(
                path="index.html",
                content=f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{project_name}</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h1>Welcome to {project_name}</h1>
        <p>{prompt}</p>
        <p>This is a mock project for testing.</p>
    </div>
    <script src="script.js"></script>
</body>
</html>
''',
                language="html"
            ),
            FileModel(
                path="style.css",
                content='''* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    line-height: 1.6;
    padding: 20px;
    background: #f4f4f4;
}

.container {
    max-width: 800px;
    margin: 0 auto;
    background: white;
    padding: 30px;
    border-radius: 8px;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

h1 {
    color: #333;
    margin-bottom: 20px;
}

p {
    color: #666;
    margin-bottom: 10px;
}
''',
                language="css"
            ),
            FileModel(
                path="script.js",
                content='''console.log("Page loaded successfully!");

document.addEventListener('DOMContentLoaded', function() {
    console.log("DOM fully loaded");
});
''',
                language="javascript"
            ),
            FileModel(
                path="README.md",
                content=f'''# {project_name}

{prompt}

## Setup

Simply open `index.html` in your web browser.

## Description

This is a mock project generated for testing purposes.
''',
                language="markdown"
            )
        ]
        dependencies = []
        run_commands = ["Open index.html in a web browser"]
        setup_instructions = [
            "No installation required",
            "Simply open index.html in your web browser"
        ]
    
    else:
        # Generic fallback
        files = [
            FileModel(
                path="main.txt",
                content=f"Project: {project_name}\n\nDescription: {prompt}\n\nThis is a mock project for testing.",
                language="text"
            ),
            FileModel(
                path="README.md",
                content=f"# {project_name}\n\n{prompt}\n\nThis is a mock project for testing purposes.",
                language="markdown"
            )
        ]
        dependencies = []
        run_commands = ["See README.md for instructions"]
        setup_instructions = ["This is a mock project for testing"]
    
    return ProjectResponse(
        project_name=project_name,
        description=f"Mock project: {prompt}",
        files=files,
        dependencies=dependencies,
        run_commands=run_commands,
        setup_instructions=setup_instructions
    )

async def mock_generate_ai_response(prompt: str) -> str:
    """
    Generate a mock AI response for testing
    """
    await asyncio.sleep(0.5)
    
    return f"""Based on your requirements, here's a comprehensive analysis:

OVERVIEW
Your project idea shows great potential. This is a mock response generated for testing purposes when API keys are not configured.

KEY RECOMMENDATIONS
• Focus on core functionality first
• Implement proper error handling
• Use modern best practices
• Consider scalability from the start

TECHNICAL APPROACH
1. Start with a solid architecture
2. Build incrementally
3. Test thoroughly
4. Document as you go

NEXT STEPS
Begin with the MVP features and iterate based on feedback. This mock response demonstrates the expected format.

Note: This is a mock response. Configure your GITHUB_TOKEN in Backend/.env for real AI responses."""

async def mock_regenerate_file(file_path: str, context: str, instruction: str) -> Dict[str, str]:
    """
    Mock file regeneration for testing
    """
    await asyncio.sleep(0.5)
    
    ext = file_path.split('.')[-1] if '.' in file_path else 'txt'
    
    content = f"""# {file_path}
# Updated based on: {instruction}

# This is a mock regenerated file for testing purposes
# Configure GITHUB_TOKEN in Backend/.env for real AI-powered regeneration

# Context: {context[:100]}...

# Your updated code would go here
"""
    
    return {
        "file_path": file_path,
        "content": content,
        "language": ext
    }
