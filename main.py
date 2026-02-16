import os
from dotenv import load_dotenv

from google import genai
from google.genai import types
import argparse

from prompts import system_prompt
from call_functions import available_functions
from call_functions import call_function



def main():

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key not found")

    client = genai.Client(api_key=api_key)


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    print("Hello from ai-ag!")

    for _ in range(20):
    
        reply = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt, 
                temperature=0),
            
        )

        if reply.usage_metadata == None:
            raise RuntimeError("no response")
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {reply.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {reply.usage_metadata.candidates_token_count}")
        
        for c in reply.candidates or []:
            if c.content:
                messages.append(c.content)

        if reply.function_calls:
            results_list = []
            for function_call in reply.function_calls:
                #print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception("function call results 'parts' not found")
                if function_call_result.parts[0].function_response == None:
                    raise Exception("parts.function_response is None")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("parts.function_response.response is None")
                
                results_list.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts=results_list))
        else:
            print("Final response:")
            print(reply.text)
            return
        
    else:
        print("Maximum iterations reached")
        sys.exit(1)
    
    


if __name__ == "__main__":
    main()
