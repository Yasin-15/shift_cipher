import tkinter as tk
from tkinter import messagebox
from cipher import encrypt, decrypt

class ShiftCipherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Shift Cipher Tool")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # Style configuration
        self.bg_color = "#f0f2f5"
        self.primary_color = "#4a90e2"
        self.text_color = "#333333"
        self.font_style = ("Helvetica", 10)
        self.header_font = ("Helvetica", 14, "bold")
        
        self.root.configure(bg=self.bg_color)
        
        self.create_widgets()

    def create_widgets(self):
        # Header
        header_label = tk.Label(self.root, text="Shift Cipher / Caesar Cipher", 
                                font=self.header_font, bg=self.bg_color, fg=self.text_color)
        header_label.pack(pady=20)
        
        # Input Frame
        input_frame = tk.Frame(self.root, bg=self.bg_color)
        input_frame.pack(pady=10, padx=20, fill="x")
        
        # Shift Key Input
        key_frame = tk.Frame(self.root, bg=self.bg_color)
        key_frame.pack(pady=5)
        
        tk.Label(key_frame, text="Shift Key (Integer):", font=self.font_style, 
                 bg=self.bg_color, fg=self.text_color).pack(side=tk.LEFT, padx=5)
        
        self.shift_entry = tk.Entry(key_frame, width=10, font=self.font_style)
        self.shift_entry.pack(side=tk.LEFT, padx=5)
        self.shift_entry.insert(0, "3") # Default Value
        
        # Message Input
        tk.Label(self.root, text="Enter Message:", font=self.font_style, 
                 bg=self.bg_color, fg=self.text_color).pack(pady=(10, 0))
        
        self.input_text = tk.Text(self.root, height=4, width=50, font=self.font_style)
        self.input_text.pack(pady=5)
        
        # Buttons
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(pady=15)
        
        encrypt_btn = tk.Button(button_frame, text="Encrypt", command=self.do_encrypt,
                                bg=self.primary_color, fg="white", font=("Helvetica", 10, "bold"),
                                padx=15, pady=5, relief="flat")
        encrypt_btn.pack(side=tk.LEFT, padx=10)
        
        decrypt_btn = tk.Button(button_frame, text="Decrypt", command=self.do_decrypt,
                                bg="#e24a4a", fg="white", font=("Helvetica", 10, "bold"),
                                padx=15, pady=5, relief="flat")
        decrypt_btn.pack(side=tk.LEFT, padx=10)
        
        # Result Output
        tk.Label(self.root, text="Result:", font=self.font_style, 
                 bg=self.bg_color, fg=self.text_color).pack(pady=(10, 0))
        
        self.output_text = tk.Text(self.root, height=4, width=50, font=self.font_style, state="disabled")
        self.output_text.pack(pady=5)

    def get_shift(self):
        try:
            return int(self.shift_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Shift key must be an integer.")
            return None

    def do_encrypt(self):
        shift = self.get_shift()
        if shift is not None:
            text = self.input_text.get("1.0", tk.END).strip()
            if not text:
                messagebox.showwarning("Empty Input", "Please enter some text to encrypt.")
                return
            
            encrypted = encrypt(text, shift)
            self.display_result(encrypted)

    def do_decrypt(self):
        shift = self.get_shift()
        if shift is not None:
            text = self.input_text.get("1.0", tk.END).strip()
            if not text:
                messagebox.showwarning("Empty Input", "Please enter some text to decrypt.")
                return
            
            decrypted = decrypt(text, shift)
            self.display_result(decrypted)
            
    def display_result(self, text):
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = ShiftCipherApp(root)
    root.mainloop()
