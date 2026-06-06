knowledge_base = {
    "что такое python": [
        {"answer": "Python — это язык программирования.", "rating": 5},
        {"answer": "Python используют для сайтов, ботов, анализа данных и ИИ.", "rating": 4}
    ],
    "что такое html": [
        {"answer": "HTML — это язык разметки для создания структуры веб-страниц.", "rating": 5}
    ]
}


def get_best_answer(question):
    question = question.lower().strip()

    if question not in knowledge_base:
        return None

    answers = knowledge_base[question]
    best_answer = max(answers, key=lambda item: item["rating"])

    return best_answer


def add_answer(question, answer, rating=3):
    question = question.lower().strip()

    if question not in knowledge_base:
        knowledge_base[question] = []

    knowledge_base[question].append({
        "answer": answer,
        "rating": rating
    })


while True:
    question = input("\nВведите вопрос или 'exit': ")

    if question.lower() == "exit":
        print("Работа завершена.")
        break

    best = get_best_answer(question)

    if best is None:
        print("Я не знаю ответа на этот вопрос.")
        new_answer = input("Напишите правильный ответ: ")
        add_answer(question, new_answer)
        print("Ответ сохранён.")

    else:
        print("Ответ:", best["answer"])

        choice = input("Хотите добавить другой вариант ответа? да/нет: ")

        if choice.lower() == "да":
            new_answer = input("Введите новый вариант ответа: ")
            rating = int(input("Оцените ответ от 1 до 5: "))
            add_answer(question, new_answer, rating)
            print("Новый вариант сохранён.")

        else:
            rating = int(input("Оцените этот ответ от 1 до 5: "))
            best["rating"] = rating
            print("Оценка сохранена.")