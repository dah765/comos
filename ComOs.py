import os
import sys
import time
import json

# Включаем поддержку ANSI
os.system("")

# --- Цвета ---
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

# --- Файлы для хранения ---
USERS_FILE = "users.json"

# --- ФС шаблон ---
fs_template = {
    "readme.txt": {"type": "file", "desc": "Добро пожаловать в ComOS!", "content": ""},
    "logo.txt": {"type": "file", "desc": "🚀 ComOS Logo", "content": ""},
    "notes.txt": {"type": "file", "desc": "Заметки пользователя...", "content": ""},
    "folder1": {"type": "folder", "desc": "Папка 1", "content": {}},
    "folder2": {"type": "folder", "desc": "Папка 2", "content": {}}
}

# --- Загрузка данных ---
if os.path.exists(USERS_FILE):
    with open(USERS_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
        users = data.get("users", {})
        user_fs = data.get("fs", {})
else:
    users = {}
    user_fs = {}

def save_data():
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump({"users": users, "fs": user_fs}, f, indent=2, ensure_ascii=False)

# --- UI функции ---
def draw_welcome_box():
    text1 = "ComOS"
    text2 = "Добро пожаловать!"
    width = max(len(text1), len(text2)) + 6
    print(YELLOW + "┌" + "─" * width + "┐")
    print("│" + text1.center(width) + "│")
    print("│" + text2.center(width) + "│")
    print("└" + "─" * width + "┘" + RESET + "\n")

def draw_files_desktop(cur, current_path):
    items = list(cur.keys())
    print(YELLOW + "┌" + "─"*70 + "┐")
    print("│" + f" Рабочий стол /{'/'.join(current_path)}".ljust(70) + "│")
    print("├" + "─"*70 + "┤")
    
    row = ""
    count = 0
    for name, item in cur.items():
        color = BLUE if item["type"]=="folder" else GREEN
        label = "[П]" if item["type"]=="folder" else "[Ф]"
        box = color + f"{label} {name[:12]}{RESET}".ljust(22)
        row += box
        count += 1
        if count % 3 == 0:
            print("│" + row.ljust(70) + "│")
            row = ""
    if row:
        print("│" + row.ljust(70) + "│")
    print("└" + "─"*70 + "┘" + RESET)

def easter_67():
    msg = "SIXSEVEEEN"
    width = 50
    for _ in range(10):
        for i in range(width):
            print(" " * i + RED + msg + RESET, end="\r")
            time.sleep(0.05)
    print("\n")

# --- ComOS ---
def comos(user):
    current_path = ["root"]
    cur = user_fs[user]

    draw_welcome_box()
    print("Введите 'help' для списка команд.\n")
    draw_files_desktop(cur, current_path)

    while True:
        cmd = input(CYAN + "ComOS> " + RESET).strip()

        if cmd == "help":
            print("Доступные команды:")
            print(" - help, ls, info <файл>, cd <папка>, mkdir <папка>, rm <файл/папка>")
            print(" - rename <старое> <новое>, touch <файл>, open <файл>, edit <файл>")
            print(" - pwd, clear, 67 (пасхалка)\n")

        elif cmd == "67":
            easter_67()

        elif cmd == "ls":
            for name, item in cur.items():
                typ = item["type"]
                desc = item.get("desc", "")
                print(f"{name:15} | {typ:6} | {desc}")
            print()
            draw_files_desktop(cur, current_path)

        elif cmd.startswith("info "):
            fname = cmd[5:]
            if fname in cur:
                item = cur[fname]
                typ = item["type"]
                desc = item.get("desc", "")
                print(f"Имя: {fname}\nТип: {typ}\nОписание: {desc}\n")
            else:
                print(f"'{fname}' не найдено\n")

        elif cmd.startswith("cd "):
            folder = cmd[3:]
            if folder == "..":
                if len(current_path) > 1:
                    current_path.pop()
            elif folder in cur and cur[folder]["type"] == "folder":
                current_path.append(folder)
            else:
                print(f"Папка '{folder}' не найдена\n")

        elif cmd.startswith("mkdir "):
            folder = cmd[6:]
            if folder in cur:
                print(f"'{folder}' уже существует\n")
            else:
                cur[folder] = {"type": "folder", "desc": f"Папка {folder}", "content": {}}
                save_data()
                print(f"Папка '{folder}' создана\n")

        elif cmd.startswith("touch "):
            fname = cmd[6:]
            if fname in cur:
                print(f"'{fname}' уже существует\n")
            else:
                cur[fname] = {"type": "file", "desc": "", "content": ""}
                save_data()
                print(f"Файл '{fname}' создан\n")

        elif cmd.startswith("open "):
            fname = cmd[5:]
            if fname in cur and cur[fname]["type"] == "file":
                print(cur[fname]["content"] + "\n")
            else:
                print(f"Файл '{fname}' не найден\n")

        elif cmd.startswith("edit "):
            fname = cmd[5:]
            if fname in cur and cur[fname]["type"] == "file":
                print("Введите текст, пустая строка = конец:")
                lines = []
                while True:
                    line = input()
                    if line == "":
                        break
                    lines.append(line)
                cur[fname]["content"] = "\n".join(lines)
                save_data()
                print(f"Файл '{fname}' сохранён\n")
            else:
                print(f"Файл '{fname}' не найден\n")

        elif cmd.startswith("rename "):
            parts = cmd.split()
            if len(parts) == 3:
                old, new = parts[1], parts[2]
                if old in cur:
                    cur[new] = cur.pop(old)
                    save_data()
                    print(f"'{old}' переименован в '{new}'\n")
                else:
                    print(f"'{old}' не найден\n")
            else:
                print("Использование: rename <старое> <новое>\n")

        elif cmd == "pwd":
            print("/" + "/".join(current_path) + "\n")

        elif cmd == "clear":
            os.system('cls' if os.name=='nt' else 'clear')
            draw_welcome_box()
            draw_files_desktop(cur, current_path)

        else:
            print(f"Неизвестная команда: {cmd}\n")

# --- Регистрация / вход ---
def start_menu():
    while True:
        print("1. Вход")
        print("2. Регистрация")
        choice = input("Выберите опцию: ").strip()
        if choice == "1":
            user = input("Логин: ").strip()
            pwd = input("Пароль: ").strip()
            if user in users and users[user] == pwd:
                print(f"Добро пожаловать, {user}!\n")
                comos(user)
            else:
                print("Неверный логин или пароль!\n")
        elif choice == "2":
            user = input("Логин: ").strip()
            if user in users:
                print("Пользователь уже существует! Попробуйте войти.\n")
                continue
            pwd = input("Пароль: ").strip()
            users[user] = pwd
            user_fs[user] = fs_template.copy()
            save_data()
            print(f"Пользователь '{user}' создан! Теперь можно войти.\n")
        else:
            print("Неверный выбор!\n")

if __name__ == "__main__":
    start_menu()