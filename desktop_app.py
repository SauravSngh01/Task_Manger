import customtkinter as ctk
import requests

API_URL = "http://127.0.0.1:8000"

class TaskManagerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Task Manager Pro ")
        # Made the window wider to fit the columns nicely
        self.geometry("1000x700") 
        
        # Main window layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # 1. Header
        self.title_label = ctk.CTkLabel(self, text="Task Board", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=0, column=0, pady=(20, 10))

        # 2. Add Task Area
        self.add_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.add_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.add_frame.grid_columnconfigure(0, weight=1)

        self.task_entry = ctk.CTkEntry(self.add_frame, placeholder_text="Enter a new task...", height=40)
        self.task_entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")

        self.add_btn = ctk.CTkButton(self.add_frame, text="Add Task", command=self.add_task, height=40)
        self.add_btn.grid(row=0, column=1)

        # 3. KANBAN BOARD AREA (The Partitions)
        self.board_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.board_frame.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        
        # Configure 3 equal columns for the board
        self.board_frame.grid_columnconfigure((0, 1, 2), weight=1)
        self.board_frame.grid_rowconfigure(0, weight=1)

        # Create the 3 columns
        self.todo_col = ctk.CTkScrollableFrame(self.board_frame, label_text="TO DO", fg_color="gray10")
        self.todo_col.grid(row=0, column=0, padx=10, pady=5, sticky="nsew")

        self.in_progress_col = ctk.CTkScrollableFrame(self.board_frame, label_text="IN PROGRESS", fg_color="gray10")
        self.in_progress_col.grid(row=0, column=1, padx=10, pady=5, sticky="nsew")

        self.done_col = ctk.CTkScrollableFrame(self.board_frame, label_text="DONE", fg_color="gray10")
        self.done_col.grid(row=0, column=2, padx=10, pady=5, sticky="nsew")

        self.load_tasks()

    def load_tasks(self):
        # Clear all columns first
        for col in [self.todo_col, self.in_progress_col, self.done_col]:
            for widget in col.winfo_children():
                widget.destroy()
                
        try:
            response = requests.get(f"{API_URL}/tasks/")
            if response.status_code == 200:
                for task in response.json():
                    # Decide which column to put the task in
                    if task['status'] == "To Do":
                        self.create_task_card(task, self.todo_col)
                    elif task['status'] == "In Progress":
                        self.create_task_card(task, self.in_progress_col)
                    elif task['status'] == "Done":
                        self.create_task_card(task, self.done_col)
                    else:
                        # Fallback just in case
                        self.create_task_card(task, self.todo_col)
        except:
            self.show_error("Backend offline. Run: uvicorn app.main:app")

    def create_task_card(self, task, parent_column):
        # The main card for each task
        card_frame = ctk.CTkFrame(parent_column, fg_color=("gray80", "gray20"))
        card_frame.pack(fill="x", pady=5, padx=5)

        # Task Title
        title_lbl = ctk.CTkLabel(card_frame, text=task['title'], font=ctk.CTkFont(size=14, weight="bold"), wraplength=250)
        title_lbl.pack(anchor="w", padx=10, pady=(10, 0))

        # Bottom row of the card (Buttons)
        btn_frame = ctk.CTkFrame(card_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=5, pady=10)

        details_btn = ctk.CTkButton(btn_frame, text="⚙️ Details", width=60, height=24, fg_color="gray30", command=lambda t=task: self.open_task_layer(t))
        details_btn.pack(side="left", padx=5)

        # Only show the "Done" button if it's not already in the Done column
        if task['status'] != "Done":
            done_btn = ctk.CTkButton(btn_frame, text="✔", width=30, height=24, fg_color="green", hover_color="darkgreen", command=lambda t=task: self.mark_done(t))
            done_btn.pack(side="right", padx=5)

    def mark_done(self, task):
        requests.put(f"{API_URL}/tasks/{task['id']}/status?status=Done")
        self.load_tasks()

    def delete_task(self, task_id, window):
        requests.delete(f"{API_URL}/tasks/{task_id}")
        window.destroy() 
        self.load_tasks() 
        
    def update_task_status(self, task_id, new_status, window):
        # Save the new status from the dropdown
        requests.put(f"{API_URL}/tasks/{task_id}/status?status={new_status}")
        window.destroy()
        self.load_tasks()

    # --- THE "LAYER FORMAT" (Detailed View) ---
    def open_task_layer(self, task):
        popup = ctk.CTkToplevel(self)
        popup.title(f"Task Details: {task['title']}")
        popup.geometry("400x500")
        popup.attributes("-topmost", True) 

        ctk.CTkLabel(popup, text="Task Name:", font=ctk.CTkFont(weight="bold")).pack(pady=(20, 5))
        title_entry = ctk.CTkEntry(popup, width=300)
        title_entry.insert(0, task['title'])
        title_entry.pack(pady=5)

        ctk.CTkLabel(popup, text="Status:", font=ctk.CTkFont(weight="bold")).pack(pady=(10, 5))
        status_menu = ctk.CTkOptionMenu(popup, values=["To Do", "In Progress", "Done"])
        status_menu.set(task['status'])
        status_menu.pack(pady=5)

        ctk.CTkLabel(popup, text="Comments (Requires DB Update):", font=ctk.CTkFont(weight="bold")).pack(pady=(20, 5))
        ctk.CTkTextbox(popup, width=300, height=100).pack(pady=5)

        btn_frame = ctk.CTkFrame(popup, fg_color="transparent")
        btn_frame.pack(side="bottom", pady=20)

        # Update the save button to actually save the status change
        ctk.CTkButton(btn_frame, text="Save Updates", command=lambda: self.update_task_status(task['id'], status_menu.get(), popup)).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Delete Task", fg_color="red", hover_color="darkred", command=lambda: self.delete_task(task['id'], popup)).pack(side="left", padx=10)

    def add_task(self):
        title = self.task_entry.get().strip()
        if not title: return
        try:
            requests.post(f"{API_URL}/tasks/", json={"title": title, "status": "To Do", "project_id": 1})
            self.task_entry.delete(0, 'end')
            self.load_tasks()
        except:
            self.show_error("Backend offline.")

    def show_error(self, message):
        # If there's an error, show it in the To Do column as a fallback
        ctk.CTkLabel(self.todo_col, text=message, text_color="red").pack(pady=20)

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    app = TaskManagerApp()
    app.mainloop()