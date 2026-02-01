import tkinter as tk
import math

class Kalkulator(tk.Tk):
    def __init__(self):
        super().__init__() # super() oznacza: „wywołaj metodę klasy nadrzędnej (tk.Tk)”

        self.focus_set() # ustawienie focusu okna czyli nie trzeba klikać na okno aby focus był na nie

        self.bg_color = "#1e1e1e"
        self.display_bg = "#252526"
        self.display_fg = "#ffffff"
        self.button_bg = "#333333"
        self.button_fg = "#ffffff"
        self.button_active = "#444444"

        self.configure(bg=self.bg_color)
        
        self.title("Kalkulator") # Logiczne samo w sobie
        self.geometry("300x400")
        self.resizable(False, False)

        self.expression = "" # "Pamięć" kalkulatora w takim znaczeniu że zapamiętuje jakie działanie aktualnie robimy, każdy znak np. "1" "+" "1" "=" ... etc.

        self.display = tk.Entry( # "tk.Entry to jednolinijkowe pole tekstowe w Tkinterze."
            self,
            font = ("Consolas", 20),
            borderwidth=5,
            relief="ridge", # określa styl obramowania: - "flat" - płaski; "sunken" - wklęsły (można zamienić)
            justify="right",

            bg=self.display_bg, # te trzy linijki do ciemnego motywu
            fg=self.display_fg,
            insertbackground=self.display_fg # to kolor kursora
        )
        self.display.pack(fill="x", padx=10, pady=10, ipady=10) # Umieszcza widget "display" w oknie. Bez tej linijki widget ISTNIEJE lecz nie pojawi się w oknie, nie jest jak gdyby wywołany.
        # fill = "x" znaczy że jest na całą szerokość okna, padx/padt to zewnętrzne marginesy, ipady to wewnętrzne powiększenie grubości
        
        # Keypad
        keypad = tk.Frame(self, bg=self.bg_color) # Drugi parametr dodany do ciemnego motywu
        keypad.pack(expand=True, fill = "both")

        font = ("Arial", 16)

        ce_button = tk.Button(
            keypad,
            text="CE",
            font=font,

            bg=self.button_bg, # poniższe linijki do ciemnego motywu
            fg=self.button_fg,
            activebackground=self.button_active,
            activeforeground=self.button_fg,

            command= lambda: self.backspace()
        )

        ce_button.grid(
            row=0,
            column = 2,
            columnspan=2,
            sticky="nsew",
            padx=5,
            pady=5
        )

        c_button = tk.Button(
            keypad,
            text="C",
            font=font,

            bg=self.button_bg, # Poniższe linijki do ciemnego motywu
            fg = self.button_fg,
            activebackground=self.button_active,
            activeforeground=self.button_fg,

            command = lambda: self.on_button_click("C")
        )

        c_button.grid(
            row = 0,
            column = 0,
            columnspan=2,
            sticky="nsew",
            padx=5,
            pady=5
        )

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3), 
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3), 
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3), 
            ("0", 4, 0), ("√", 4, 1), ("=", 4, 2), ("+", 4, 3), 
        ] # Jest to lista krotek
        # text → napis na przycisku (np. "7", "√"); row → wiersz w siatce; col → kolumna w siatce
        
        for (text, row, col) in buttons:
            button = tk.Button(
                keypad,
                text=text,
                font=font,

                bg=self.button_bg, # Poniższe linijki do ciemnego motywu
                fg=self.button_fg,
                activebackground=self.button_active,
                activeforeground=self.button_fg,

                command = lambda t=text: self.on_button_click(t) # lambda tworzy mała funkcję bez nazwy która uruchamiana jest dopiero przy kliknięciu
            )    # Dzięki t=text: każdy przycisk zapamiętuje swój własny tekst
            button.grid(row=row, column=col, sticky="nsew", padx=5, pady=5) # Układ przycisków w siatce; sticky="nsew" - przycisk wypełnia całą komórke siatki

            # Równe rozciąganie przycisków
            for i in range(5):
                keypad.rowconfigure(i, weight=1)
            for i in range(4):
                keypad.columnconfigure(i, weight=1)
        self.bind("<Key>", self.on_key_press) # <Key> czyli naciśniśnięcie klawisza; self bo całe okno "nasłuchuje", on_key press to metoda

    def on_key_press(self, event):
        key = event.keysym # Dla klawiszy specjalnych: np. Backspace
        char = event.char # Dla zwykłych klawiszy wpisywalnych z klawiatury np. 1234

        if char in "0123456789+-*/":
            self.on_button_click(char)
        elif key == "Return":
            self.on_button_click("=")
        elif key == "Backspace":
            self.backspace()
        elif key == "Escape":
            self.clear()

    def on_button_click(self, value): # Definiuje co dzieje się po kliknięciu danego przycisku
        if value == "=":
            self.calculate()
        elif value == "C":
            self.clear()
        elif value == "√":
            self.square_root()
        else:
            self.expression += value
            self.update_display()
    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)

    def clear(self):
        self.expression = ""
        self.display.delete(0, tk.END)

    def backspace(self):
        self.expression = self.expression[:-1]
        self.update_display()
    
    def calculate(self):
        try:
            result = eval(self.expression)
            self.expression = str(result)
            self.update_display()   
        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Błąd")
            self.expression= ""
    def square_root(self):
        try:
            value = float(self.expression)
            result = math.sqrt(value)
            self.expression = str(result)
            self.update_display()
        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Błąd")
            self.expression=""

if __name__ == "__main__":
    app = Kalkulator()
    app.mainloop()