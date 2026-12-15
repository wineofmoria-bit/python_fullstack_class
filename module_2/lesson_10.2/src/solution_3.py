def best_employee(reports: dict[str, int]) -> str:
    max_tasks: int = max(reports.values())
    best: tuple[str, ...] = tuple(name for name in reports if reports[name] == max_tasks)
    return ', '.join(best)

# Автоматический ввод:
reports: dict[str, int] = {"Анна": 5, "Боб": 7, "Сюзан": 9}
print(f"Самый ответственный: {best_employee(reports)}")
reports: dict[str, int] = {"Джон": 1, "Майк": 1, "Эмили": 1}
print(f"Самый ответственный: {best_employee(reports)}")

# Ручной ввод:
# while True:
#     reports: dict[str, int] = {}
#     while True:
#         report: tuple[str, str] = tuple(input().replace(':', ' ').split())
#         try:
#             if report:
#                 reports[report[0]] = int(report[1])
#             else:
#                 break
#         except (ValueError, IndexError):
#             print('Ввод проигнорирован: неверный формат. Попробуйте ещё раз:')
    
#     if reports:
#         print(f"Самый ответственный: {best_employee(reports)}")
#     else:
#         print('Вы никого не ввели. Попробуйте ещё раз:')