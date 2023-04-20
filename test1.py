import json
from random import randint


def question1():
    f = open("questions.json", encoding="utf8")
    data = json.load(f)
    data = dict(data)
    print(len(data["questions"]))
    rand = randint(0,len(data["questions"]) - 1)
    print(rand)
    question = data["questions"][rand]
    print(question)
    print(question["choices"])


def comptiaquiz():
    f = open("comptiaquestions.json", encoding="utf8")
    data = json.load(f)
    rand = randint(0, len(data) - 1 )
    question = data[rand]["question"]
    choices = data[rand]["choices"]
    answer = data[rand]["answer"]
    print(question)
    answer = [*answer]
    choices = choices.split("\n")
    print(answer)
    print(choices)
    return question,choices,answer

comptiaquiz()