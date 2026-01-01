from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel


app = FastAPI()

class AnalyzePRRequest(BaseModel):
    repo_url : str
    pr_number : int
    github_token : Optional[str] = None


async def start_task_request(task_request : AnalyzePRRequest):
    data = {
        "repo_url" : task_request.repo_url,
        "pr_number" : task_request.pr_number,
        "github_token" : task_request.github_token,

     }
    print(data)
    return {"task_id":"12", "status": "Task initiated!"}



import random

def guess_number():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("I'm thinking of a number between 1 and 100.")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            
            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"Correct! You found it in {attempts} attempts.")
                break
        except ValueError:
            print("Please enter a valid number.")

if __name__ == "__main__":
    guess_number()
