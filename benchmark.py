import csv
import time
from test_data import TEST_CASES

import engines.google_snippet as google
import engines.ddg_snippet as ddg


def run_benchmark():
    engines = [("Google", google.search), ("DuckDuckGo", ddg.search)]

    report = []
    print(f"Начинаю тест {len(TEST_CASES)} вопросов...")

    for query in TEST_CASES:
        row = {"Вопрос": query}
        for name, search_func in engines:
            start_time = time.time()
            try:
                answer = search_func(query, "ru")
            except Exception as e:
                answer = f"Ошибка: {e}"

            elapsed = time.time() - start_time
            row[f"{name}_Ответ"] = answer
            row[f"{name}_Время"] = round(elapsed, 2)
            row[f"{name}_Статус"] = "✅" if answer and "Ошибка" not in answer else "❌"

        report.append(row)
        print(f"Обработан вопрос: {query}")

    keys = report[0].keys()
    with open("benchmark_results.csv", "w", newline="", encoding="utf-16") as f:
        dict_writer = csv.DictWriter(f, fieldnames=keys)
        dict_writer.writeheader()
        dict_writer.writerows(report)


if __name__ == "__main__":
    run_benchmark()
