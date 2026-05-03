import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class BookTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Book Tracker")
        self.root.geometry("800x600")
        
        # Список для хранения книг
        self.books = []
        self.filename = "books.json"
        
        # Загрузка сохраненных данных
        self.load_books()
        
        # Создание интерфейса
        self.create_widgets()
        
        # Обновление таблицы
        self.update_table()
    
    def create_widgets(self):
        # Рамка для ввода данных
        input_frame = tk.LabelFrame(self.root, text="Информация о книге", padx=10, pady=10)
        input_frame.pack(pady=10, padx=10, fill="x")
        
        # Поле для названия
        tk.Label(input_frame, text="Название книги:").grid(row=0, column=0, sticky="w", pady=5)
        self.title_entry = tk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, pady=5, padx=5)
        
        # Поле для автора
        tk.Label(input_frame, text="Автор:").grid(row=1, column=0, sticky="w", pady=5)
        self.author_entry = tk.Entry(input_frame, width=30)
        self.author_entry.grid(row=1, column=1, pady=5, padx=5)
        
        # Поле для жанра
        tk.Label(input_frame, text="Жанр:").grid(row=2, column=0, sticky="w", pady=5)
        self.genre_entry = tk.Entry(input_frame, width=30)
        self.genre_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Поле для количества страниц
        tk.Label(input_frame, text="Количество страниц:").grid(row=3, column=0, sticky="w", pady=5)
        self.pages_entry = tk.Entry(input_frame, width=30)
        self.pages_entry.grid(row=3, column=1, pady=5, padx=5)
        
        # Кнопка добавления
        self.add_button = tk.Button(input_frame, text="Добавить книгу", command=self.add_book, 
                                   bg="lightgreen", font=("Arial", 10, "bold"))
        self.add_button.grid(row=4, column=0, columnspan=2, pady=10)
        
        # Рамка для фильтрации
        filter_frame = tk.LabelFrame(self.root, text="Фильтрация", padx=10, pady=10)
        filter_frame.pack(pady=10, padx=10, fill="x")
        
        # Фильтр по жанру
        tk.Label(filter_frame, text="Фильтр по жанру:").grid(row=0, column=0, sticky="w", pady=5)
        self.filter_genre_entry = tk.Entry(filter_frame, width=20)
        self.filter_genre_entry.grid(row=0, column=1, pady=5, padx=5)
        
        # Фильтр по страницам
        tk.Label(filter_frame, text="Страниц больше:").grid(row=1, column=0, sticky="w", pady=5)
        self.filter_pages_entry = tk.Entry(filter_frame, width=10)
        self.filter_pages_entry.grid(row=1, column=1, sticky="w", pady=5, padx=5)
        
        # Кнопка фильтрации
        self.filter_button = tk.Button(filter_frame, text="Применить фильтр", command=self.apply_filter,
                                      bg="lightblue")
        self.filter_button.grid(row=2, column=0, columnspan=2, pady=10)
        
        # Кнопка сброса фильтра
        self.reset_button = tk.Button(filter_frame, text="Сбросить фильтр", command=self.reset_filter,
                                      bg="lightgray")
        self.reset_button.grid(row=2, column=2, padx=10)
        
        # Рамка для таблицы
        table_frame = tk.LabelFrame(self.root, text="Список прочитанных книг", padx=10, pady=10)
        table_frame.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Создание таблицы
        columns = ("Название", "Автор", "Жанр", "Страницы")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Настройка заголовков
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        # Добавление скроллбара
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Кнопка удаления
        self.delete_button = tk.Button(self.root, text="Удалить выбранную книгу", command=self.delete_book,
                                      bg="lightcoral", font=("Arial", 10, "bold"))
        self.delete_button.pack(pady=5)
        
        # Кнопка сохранения
        self.save_button = tk.Button(self.root, text="Сохранить в JSON", command=self.save_to_json,
                                    bg="lightyellow", font=("Arial", 10, "bold"))
        self.save_button.pack(pady=5)
    
    def add_book(self):
        # Получение данных из полей ввода
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        genre = self.genre_entry.get().strip()
        pages = self.pages_entry.get().strip()
        
        # Проверка на пустые поля
        if not title or not author or not genre or not pages:
            messagebox.showerror("Ошибка", "Пожалуйста, заполните все поля!")
            return
        
        # Проверка, что количество страниц - число
        try:
            pages = int(pages)
            if pages <= 0:
                messagebox.showerror("Ошибка", "Количество страниц должно быть положительным числом!")
                return
        except ValueError:
            messagebox.showerror("Ошибка", "Количество страниц должно быть числом!")
            return
        
        # Добавление книги
        book = {
            "title": title,
            "author": author,
            "genre": genre,
            "pages": pages
        }
        
        self.books.append(book)
        
        # Очистка полей
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.pages_entry.delete(0, tk.END)
        
        # Обновление таблицы
        self.update_table()
        
        messagebox.showinfo("Успех", f"Книга '{title}' добавлена!")
    
    def update_table(self, filtered_books=None):
        # Очистка таблицы
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Определение, какие книги показывать
        books_to_show = filtered_books if filtered_books is not None else self.books
        
        # Добавление книг в таблицу
        for book in books_to_show:
            self.tree.insert("", "end", values=(book["title"], book["author"], 
                                                book["genre"], book["pages"]))
    
    def apply_filter(self):
        # Получение критериев фильтра
        filter_genre = self.filter_genre_entry.get().strip().lower()
        filter_pages = self.filter_pages_entry.get().strip()
        
        filtered_books = self.books.copy()
        
        # Фильтр по жанру
        if filter_genre:
            filtered_books = [book for book in filtered_books 
                             if filter_genre in book["genre"].lower()]
        
        # Фильтр по страницам
        if filter_pages:
            try:
                min_pages = int(filter_pages)
                filtered_books = [book for book in filtered_books 
                                 if book["pages"] > min_pages]
            except ValueError:
                messagebox.showerror("Ошибка", "Количество страниц должно быть числом!")
                return
        
        # Обновление таблицы
        self.update_table(filtered_books)
        
        # Информация о количестве найденных книг
        messagebox.showinfo("Фильтр", f"Найдено книг: {len(filtered_books)}")
    
    def reset_filter(self):
        # Очистка полей фильтра
        self.filter_genre_entry.delete(0, tk.END)
        self.filter_pages_entry.delete(0, tk.END)
        
        # Сброс таблицы
        self.update_table()
        
        messagebox.showinfo("Фильтр", "Фильтр сброшен")
    
    def delete_book(self):
        # Получение выбранного элемента
        selected = self.tree.selection()
        
        if not selected:
            messagebox.showerror("Ошибка", "Пожалуйста, выберите книгу для удаления!")
            return
        
        # Получение индекса выбранной книги
        selected_index = self.tree.index(selected[0])
        
        # Получение текущих отображаемых книг
        current_items = []
        for item in self.tree.get_children():
            values = self.tree.item(item)["values"]
            current_items.append({
                "title": values[0],
                "author": values[1],
                "genre": values[2],
                "pages": values[3]
            })
        
        # Удаление из основного списка
        for i, book in enumerate(self.books):
            if (book["title"] == current_items[selected_index]["title"] and
                book["author"] == current_items[selected_index]["author"] and
                book["pages"] == current_items[selected_index]["pages"]):
                del self.books[i]
                break
        
        # Обновление таблицы
        self.update_table()
        
        messagebox.showinfo("Успех", "Книга удалена!")
    
    def save_to_json(self):
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(self.books, file, ensure_ascii=False, indent=4)
            messagebox.showinfo("Успех", f"Данные сохранены в файл '{self.filename}'")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить файл: {str(e)}")
    
    def load_books(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    self.books = json.load(file)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить файл: {str(e)}")
                self.books = []

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    app = BookTracker(root)
    root.mainloop()