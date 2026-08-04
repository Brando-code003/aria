import numbers
import random
from chatbot.training_data import TRAINING_DATA


numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
quiz = random.sample(numbers, 2)
print(quiz)
practice = [n for n in numbers if n not in quiz]
print(practice)

def split(examples: list[tuple[str, str]], seed:int) -> tuple[list, list]:
    random.seed(seed)  
    
    quiz_count = int((len(examples) * 20) / 100)
    quiz_pile = random.sample(examples, quiz_count)
    practice_pile = [n for n in examples if n not in quiz_pile]
    return practice_pile, quiz_pile

def split_by_intent(examples: list[tuple[str, str]], seed: int) -> tuple[list, list]:
    intents = {intent for phrase, intent in examples}

    all_practices = []
    all_quiz = []

    for intent in intents:
        this_intents_examples = [pair for pair in examples if pair[1] == intent]
        this_practice, this_quiz = split(this_intents_examples, seed)
        all_practices += this_practice
        all_quiz += this_quiz
        

    return all_practices, all_quiz
        

if __name__ == "__main__":
    practice, quiz = split_by_intent(TRAINING_DATA, seed = 42)
    print("Practice", [p for p in practice])
    print("Quiz", [q for q in quiz])
        
        
