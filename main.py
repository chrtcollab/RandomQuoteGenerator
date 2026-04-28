
import tkinter as tk
from tkinter import ttk, messagebox
import random
import json
import os
from datetime import datetime

DATA_FILE = "quotes.json"

class QuoteGenerator:
    """Основной класс приложения"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("700x600")
        self.root.resizable(True, True)
        
        # Загрузка данных
        self.quotes = []
        self.history = []
        self.load_data()
        
        # Настройка GUI
        self.setup_styles()
        self.create_widgets()
        self.update_history_display()
        
    def setup_styles(self):
        """Настройка стилей интерфейса"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Цветовая схема
        self.bg_color = "#f0f4f8"
        self.primary_color = "#4a90e2"
        self.secondary_color = "#50c878"
        self.danger_color = "#e74c3c"
        
        self.root.configure(bg=self.bg_color)
        
    def load_data(self):
        """Загрузка данных из JSON файла"""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.quotes = data.get("quotes", [])
                    self.history = data.get("history", [])
            except:
                self.create_default_quotes()
        else:
            self.create_default_quotes()
            
    def create_default_quotes(self):
        """Создание начальных цитат"""
        self.quotes = [
            {"text": "Будь изменением, которое ты хочешь видеть в мире.", 
             "author": "Махатма Ганди", "topic": "мотивация"},
            {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", 
             "author": "Джон Леннон", "topic": "жизнь"},
            {"text": "Не бойтесь жизни. Верьте, что жизнь стоит того, чтобы жить.", 
             "author": "Уильям Джеймс", "topic": "мудрость"},
            {"text": "Программирование — это искусство рассказывать компьютеру, что делать.", 
             "author": "Аноним", "topic": "программирование"},
            {"text": "Единственный способ сделать отличную работу — любить то, что ты делаешь.", 
             "author": "Стив Джобс", "topic": "работа"}
        ]
        self.history = []
        self.save_data()
        
    def save_data(self):
        """Сохранение данных в JSON"""
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump({
                "quotes": self.quotes, 
                "history": self.history
            }, f, indent=2, ensure_ascii=False)
            
    def create_widgets(self):
        """Создание всех виджетов интерфейса"""
        # Верхняя панель с заголовком
        self.create_header()
        
        # Основная панель с цитатой
        self.create_quote_panel()
        
        # Панель фильтрации
        self.create_filter_panel()
        
        # Панель истории
        self.create_history_panel()
        
        # Нижняя панель для добавления цитат
        self.create_add_panel()
        
    def create_header(self):
        """Создание заголовка"""
        header_frame = tk.Frame(self.root, bg=self.primary_color, height=60)
        header_frame.pack(fill="x", pady=(0, 10))
        header_frame.pack_propagate(False)
        
        title = tk.Label(header_frame, text="✨ Random Quote Generator ✨", 
                        font=("Arial", 18, "bold"), bg=self.primary_color, fg="white")
        title.pack(expand=True)
        
    def create_quote_panel(self):
        """Панель отображения цитаты"""
        quote_container = tk.Frame(self.root, bg=self.bg_color)
        quote_container.pack(fill="x", padx=20, pady=10)
        
        self.quote_frame = tk.Frame(quote_container, bg="white", relief="ridge", bd=2)
        self.quote_frame.pack(fill="both", expand=True)
        
        self.quote_text = tk.Text(s

elf.quote_frame, height=6, wrap="word", 
                                  font=("Georgia", 12), bg="white", 
                                  relief="flat", padx=15, pady=15)
        self.quote_text.pack(fill="both", expand=True)
        
        # Кнопка генерации
        self.generate_btn = tk.Button(quote_container, text="🎲 Сгенерировать цитату", 
                                      command=self.generate_quote,
                                      bg=self.primary_color, fg="white",
                                      font=("Arial", 11, "bold"),
                                      cursor="hand2", relief="flat", padx=20, pady=10)
        self.generate_btn.pack(pady=10)
        
    def create_filter_panel(self):
        """Панель фильтрации"""
        filter_frame = tk.LabelFrame(self.root, text="🔍 Фильтрация цитат", 
                                     bg=self.bg_color, font=("Arial", 10, "bold"))
        filter_frame.pack(fill="x", padx=20, pady=5)
        
        # Автор
        tk.Label(filter_frame, text="Автор:", bg=self.bg_color, font=("Arial", 10)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.author_filter = tk.Entry(filter_frame, width=25, font=("Arial", 10))
        self.author_filter.grid(row=0, column=1, padx=5, pady=5)
        
        # Тема
        tk.Label(filter_frame, text="Тема:", bg=self.bg_color, font=("Arial", 10)).grid(row=0, column=2, padx=5, pady=5, sticky="e")
        self.topic_filter = tk.Entry(filter_frame, width=25, font=("Arial", 10))
        self.topic_filter.grid(row=0, column=3, padx=5, pady=5)
        
        # Кнопки
        self.apply_filter_btn = tk.Button(filter_frame, text="Применить", 
                                          command=self.filter_quotes,
                                          bg=self.secondary_color, fg="white",
                                          font=("Arial", 9), cursor="hand2")
        self.apply_filter_btn.grid(row=0, column=4, padx=5, pady=5)
        
        self.clear_filter_btn = tk.Button(filter_frame, text="Сбросить", 
                                          command=self.clear_filters,
                                          bg="gray", fg="white",
                                          font=("Arial", 9), cursor="hand2")
        self.clear_filter_btn.grid(row=0, column=5, padx=5, pady=5)
        
    def create_history_panel(self):
        """Панель истории"""
        history_frame = tk.LabelFrame(self.root, text="📜 История цитат", 
                                     bg=self.bg_color, font=("Arial", 10, "bold"))
        history_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Список с прокруткой
        scroll_frame = tk.Frame(history_frame, bg=self.bg_color)
        scroll_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        self.history_listbox = tk.Listbox(scroll_frame, font=("Arial", 9), 
                                          selectmode=tk.SINGLE, height=6)
        self.history_listbox.pack(side="left", fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(scroll_frame, orient="vertical", 
                                command=self.history_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.history_listbox.config(yscrollcommand=scrollbar.set)
        
        # Кнопка очистки истории
        clear_history_btn = tk.Button(history_frame, text="🗑️ Очистить историю", 
                                      command=self.clear_history,
                                      bg=self.danger_color, fg="white",
                                      font=("Arial", 9), cursor="hand2")
        clear_history_btn.pack(pady=5)
        
    def create_add_panel(self):
        """Панель добавления новых цитат"""
        add_frame = tk.LabelFrame(self.root, text="➕ Добавить новую цитату", 
                                 bg=self.bg_color, font=("Arial", 10, "bold"))
        add_frame.pack(fill="x", padx=20, pady=10)
        
        # Текст
self.bg | популярна психология
self.bg

цитаты
        tk.Label(add_frame, text="Текст цитаты:", bg=self.bg_color, font=("Arial", 10)).grid(row=0, column=0, padx=5, pady=5, sticky="ne")
        self.text_entry = tk.Text(add_frame, height=3, width=50, font=("Arial", 10))
        self.text_entry.grid(row=0, column=1, padx=5, pady=5, columnspan=3)
        
        # Автор
        tk.Label(add_frame, text="Автор:", bg=self.bg_color, font=("Arial", 10)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.author_entry = tk.Entry(add_frame, width=30, font=("Arial", 10))
        self.author_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Тема
        tk.Label(add_frame, text="Тема:", bg=self.bg_color, font=("Arial", 10)).grid(row=1, column=2, padx=5, pady=5, sticky="e")
        self.topic_entry = tk.Entry(add_frame, width=30, font=("Arial", 10))
        self.topic_entry.grid(row=1, column=3, padx=5, pady=5)
        
        # Кнопка добавления
        add_btn = tk.Button(add_frame, text="💾 Сохранить цитату", 
                           command=self.add_quote,
                           bg=self.primary_color, fg="white",
                           font=("Arial", 10, "bold"), cursor="hand2")
        add_btn.grid(row=2, column=0, columnspan=4, pady=10)
        
    def generate_quote(self):
        """Генерация случайной цитаты"""
        if not self.quotes:
            self.show_quote("❌ Нет доступных цитат!\nДобавьте новую цитату.")
            return
            
        quote = random.choice(self.quotes)
        display_text = f"✨ «{quote['text']}» ✨\n\n📝 Автор: {quote['author']}\n🏷️ Тема: {quote['topic']}"
        self.show_quote(display_text)
        
        # Сохранение в историю
        timestamp = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        history_entry = f"[{timestamp}] {quote['text'][:50]}... — {quote['author']} ({quote['topic']})"
        self.history.append(history_entry)
        self.save_data()
        self.update_history_display()
        
    def show_quote(self, text):
        """Отображение цитаты в текстовом поле"""
        self.quote_text.delete(1.0, tk.END)
        self.quote_text.insert(1.0, text)
        self.quote_text.config(state=tk.DISABLED)
        self.quote_text.config(state=tk.NORMAL)
        
    def filter_quotes(self):
        """Фильтрация цитат"""
        author = self.author_filter.get().strip().lower()
        topic = self.topic_filter.get().strip().lower()
        
        def matches(q):
            author_match = not author or author in q["author"].lower()
            topic_match = not topic or topic in q["topic"].lower()
            return author_match and topic_match
            
        filtered = [q for q in self.quotes if matches(q)]
        
        if filtered:
            quote = random.choice(filtered)
            display_text = f"🎯 Отфильтровано:\n\n«{quote['text']}»\n\n📝 Автор: {quote['author']}\n🏷️ Тема: {quote['topic']}"
            self.show_quote(display_text)
        else:
            self.show_quote("❌ Нет цитат, соответствующих фильтру.\nПопробуйте другие критерии.")
            
    def clear_filters(self):
        """Сброс фильтров"""
        self.author_filter.delete(0, tk.END)
        self.topic_filter.delete(0, tk.END)
        messagebox.showinfo("Фильтры", "Фильтры сброшены!")
        
    def clear_history(self):
        """Очистка истории"""
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.history = []
            self.save_data()
            self.update_history_display()
            messagebox.showinfo("История", "История успешно очищена!")
            
    def update_history_display(self):
        """Обновление отображения истории"""
        self.history_listbox.delete(0, tk.END)
        for entry in reversed(self.history[-20:]):  # Показываем последние 20 записей
            self.history_listbox.insert(tk.END, entry)
            
    def add_quote(self):
        """Добавление новой цитаты"""

text = self.text_entry.get(1.0, tk.END).strip()
        author = self.author_entry.get().strip()
        topic = self.topic_entry.get().strip()
        
        # Проверка на пустые строки
        if not text:
            messagebox.showerror("Ошибка", "Текст цитаты не может быть пустым!")
            return
            
        if not author:
            messagebox.showerror("Ошибка", "Укажите автора цитаты!")
            return
            
        if not topic:
            messagebox.showerror("Ошибка", "Укажите тему цитаты!")
            return
            
        # Добавление цитаты
        self.quotes.append({
            "text": text,
            "author": author,
            "topic": topic
        })
        
        # Очистка полей
        self.text_entry.delete(1.0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.topic_entry.delete(0, tk.END)
        
        self.save_data()
        messagebox.showinfo("Успех", f"Цитата успешно добавлена!\nВсего цитат: {len(self.quotes)}")
        
        # Показываем добавленную цитату
        self.show_quote(f"✅ Цитата добавлена:\n\n«{text}»\n\n📝 Автор: {author}\n🏷️ Тема: {topic}")

if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGenerator(root)
    root.mainloop()