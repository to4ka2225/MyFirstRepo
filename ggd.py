from customtkinter import *


class MainWindow(CTk):
    def __init__(self):
        super().__init__()
        self.entry = None
        super().geometry("400x300")
        self.label = None
        self.menu_frame = CTkFrame(self, width=30, height=300)
        self.menu_frame.pack_propagate(False)
        self.menu_frame.place(x=0, y=0)
        self.is_show_menu = False
        self.speed_animate_menu = -5
        self.btn = CTkButton(self, text="⏩", width = 30, 
                             command=self.toggle_show_menu)
        self.btn.place(x=0, y=0)

        self.chat_field = CTkScrollableFrame(self)
        self.chat_field.place(x=0, y=0)
        self.message_entry = CTkEntry(self, placeholder_text="Enter")
        self.send_button = CTkButton(self, text=">", width=50, height=50)
        self.send_button.place(x=0, y=0)
        
    def toggle_show_menu(self):
        if self.is_show_menu:
            self.speed_animate_menu *= -1
            self.btn.configure(text=">")
            self.show_menu()
        else:
            self.btn.configure(text="<")
            self.show_menu()
            self.label = CTkLabel(self.menu_frame, text=" =Ім'я")
            self.label.pack(pady=30)
            self.entry = CTkEntry(self.menu_frame)
            self.entry.pack(pady=30)
        self.is_show_menu = not self.is_show_menu
        
    def show_menu(self):
        self.menu_frame.configure(self.menu_frame.winfo_width()
                                  + self.speed_animate_menu,)        
        if not self.menu_frame.winfo_width() >= 200 and self.is_show_menu:
            self.after(10, self.show_menu)
        elif self.menu_frame.winfo_width() >= 40 and self.is_show_menu:
            self.after(10, self.show_menu)
        assert isinstance(self.entry,)
        if self.label and self.entry:
                self.label.destroy()
                self.entry.destroy()

window = MainWindow()
window.mainloop()
