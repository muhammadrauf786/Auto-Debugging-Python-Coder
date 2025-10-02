import argparse
import os
import sys
import subprocess
import re

try:
    import openai
except ImportError:
    openai = None

def generate_code(prompt: str, error_context: str = "") -> str:
    if not openai:
        return "print('OpenAI not installed.')"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "print('OPENAI_API_KEY not set.')"

    openai.api_key = api_key
    
    system_msg = "You are an expert Python developer. Output ONLY valid, executable Python code. Do not wrap it in markdown blockticks like ```python. Just raw code."
    
    if error_context:
        user_msg = f"The previous script failed with this error:\n{error_context}\n\nPlease fix the bug and rewrite the complete script to achieve this goal: {prompt}"
    else:
        user_msg = f"Write a complete Python script to achieve this goal: {prompt}"
        
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg}
            ],
            max_tokens=800
        )
        
        code = completion.choices[0].message.content.strip()
        # Clean up markdown if the LLM adds it anyway
        if code.startswith("```python"):
            code = code[9:]
        if code.startswith("```"):
            code = code[3:]
        if code.endswith("```"):
            code = code[:-3]
            
        return code.strip()
    except Exception as e:
        return f"# AI Error: {str(e)}"

def run_script(filepath: str) -> tuple:
    try:
        result = subprocess.run(
            [sys.executable, filepath],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "Execution timed out after 10 seconds."
    except Exception as e:
        return -1, "", str(e)

def main():
    parser = argparse.ArgumentParser(description="Auto Debugging Python Coder")
    parser.add_argument("--prompt", type=str, required=True, help="What the script should do")
    parser.add_argument("--retries", type=int, default=3, help="Maximum number of self-correction attempts")
    parser.add_argument("--file", type=str, default="generated_script.py", help="Output filename for the generated code")
    args = parser.parse_args()

    print(f"[*] Goal: {args.prompt}")
    
    error_context = ""
    
    for attempt in range(1, args.retries + 2):
        if attempt > args.retries + 1:
            print(f"[-] Reached maximum retries ({args.retries}). Aborting.")
            break
            
        print(f"\n--- Attempt {attempt} ---")
        print("[*] Generating code...")
        
        code = generate_code(args.prompt, error_context)
        
        with open(args.file, 'w', encoding='utf-8') as f:
            f.write(code)
            
        print(f"[*] Code saved to {args.file}. Executing...")
        
        ret_code, stdout, stderr = run_script(args.file)
        
        if ret_code == 0:
            print("[+] Execution Successful!")
            if stdout:
                print("Output:\n" + stdout)
            break
        else:
            print(f"[-] Execution Failed (Code {ret_code}).")
            print(f"Error:\n{stderr}")
            error_context = stderr
            print("[*] Feeding error back to LLM for self-correction...")

if __name__ == "__main__":
    main()
