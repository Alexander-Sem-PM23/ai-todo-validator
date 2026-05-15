from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)
DATA_FILE = 'todos.json'

# Имитация нейросети из Лекции 03 (TensorFlow Toxicity)
# Если в тексте есть "плохие" слова, ИИ блокирует задачу
def check_ai_toxicity(text):
    toxic_words = ['дурак', 'тупой', 'мат', 'бесит', 'плохой']
    return any(word in text.lower() for word in toxic_words)

# Функция загрузки данных из файла (требование продвинутого уровня)
def load_db():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

# Функция сохранения в файл
def save_db(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/todos', methods=['GET', 'POST'])
def handle_todos():
    todos = load_db()
    if request.method == 'POST':
        new_task = request.json
        
        # Проверка нашей "нейросетью"
        if check_ai_toxicity(new_task['text']):
            return jsonify({"error": "AI Warning: Твоє завдання звучить агресивно. Будь ввічливішим!"}), 400
        
        todos.append(new_task)
        save_db(todos)
        return jsonify(new_task), 201
    return jsonify(todos)

@app.route('/api/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):
    todos = load_db()
    if 0 <= id < len(todos):
        todos.pop(id)
        save_db(todos)
    return '', 204

if __name__ == '__main__':
    print("Сервер запущен! Открой в браузере: http://127.0.0.1:5000")
    app.run(debug=True)