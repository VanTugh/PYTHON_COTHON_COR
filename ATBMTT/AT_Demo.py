
import tkinter as tk
from tkinter import filedialog, messagebox
import random
from math import gcd

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def modinv(a, m):
    g, x, y = extended_gcd(a, m)
    if g != 1:
        raise Exception('Không tồn tại nghịch đảo')
    return x % m

def extended_gcd(a, b):
    if a == 0:
        return b, 0, 1
    g, y, x = extended_gcd(b % a, a)
    return g, x - (b // a) * y, y

def generate_keys():
    while True:
        p = random.randint(10000, 50000)
        if is_prime(p): break
    alpha = random.randint(2, p - 2)
    a = random.randint(2, p - 2)
    beta = pow(alpha, a, p)
    return p, alpha, beta, a

def encrypt(p, alpha, beta, message):
    k = random.randint(2, p - 2)
    y1 = pow(alpha, k, p)
    y2 = [(ord(char) * pow(beta, k, p)) % p for char in message]
    return y1, y2

def decrypt(p, a, y1, y2):
    s = pow(y1, a, p)
    s_inv = modinv(s, p)
    decrypted = ''.join([chr((c * s_inv) % p) for c in y2])
    return decrypted

class ElgamalApp:
    def __init__(self, root):
        self.root = root
        root.title("Hệ mã hóa Elgamal")

        self.left_frame = tk.Frame(root, padx=10, pady=10)
        self.right_frame = tk.Frame(root, padx=10, pady=10)
        self.left_frame.grid(row=0, column=0)
        self.right_frame.grid(row=0, column=1)

        self.build_encryption_ui()
        self.build_decryption_ui()

        tk.Button(root, text="Clear All", command=self.clear_all).grid(row=1, column=0, columnspan=2, pady=10)

    def build_encryption_ui(self):
        tk.Label(self.left_frame, text="Encryption").grid(row=0, column=0, columnspan=4)
        self.p_entry = tk.Entry(self.left_frame, width=5)
        self.alpha_entry = tk.Entry(self.left_frame, width=5)
        self.beta_entry = tk.Entry(self.left_frame, width=5)
        self.p_entry.grid(row=1, column=0)
        self.alpha_entry.grid(row=1, column=1)
        self.beta_entry.grid(row=1, column=2)
        tk.Button(self.left_frame, text="Generate keys", command=self.generate_keys).grid(row=1, column=3)

        tk.Label(self.left_frame, text="Original message").grid(row=2, column=0, columnspan=4)
        self.original_msg = tk.Text(self.left_frame, height=5, width=40)
        self.original_msg.grid(row=3, column=0, columnspan=4)
        tk.Button(self.left_frame, text="Import file", command=self.import_original_file).grid(row=4, column=3)
        tk.Button(self.left_frame, text="Encrypt", command=self.encrypt_message).grid(row=5, column=3)

        tk.Label(self.left_frame, text="Encrypted message").grid(row=6, column=0, columnspan=4)
        self.encrypted_msg = tk.Text(self.left_frame, height=5, width=40)
        self.encrypted_msg.grid(row=7, column=0, columnspan=4)
        tk.Button(self.left_frame, text="Save", command=self.save_encrypted).grid(row=8, column=2)
        tk.Button(self.left_frame, text="Send", command=lambda: messagebox.showinfo("Send", "Message sent!")).grid(row=8, column=3)

    def build_decryption_ui(self):
        tk.Label(self.right_frame, text="Decryption").grid(row=0, column=0, columnspan=4)
        self.p_dec_entry = tk.Entry(self.right_frame, width=5)
        self.a_entry = tk.Entry(self.right_frame, width=5)
        self.y1_entry = tk.Entry(self.right_frame, width=5)
        self.p_dec_entry.grid(row=1, column=0)
        self.a_entry.grid(row=1, column=1)
        self.y1_entry.grid(row=1, column=2)

        tk.Label(self.right_frame, text="Encrypted message").grid(row=2, column=0, columnspan=4)
        self.encrypted_input = tk.Text(self.right_frame, height=5, width=40)
        self.encrypted_input.grid(row=3, column=0, columnspan=4)
        tk.Button(self.right_frame, text="Import file", command=self.import_encrypted_file).grid(row=4, column=3)
        tk.Button(self.right_frame, text="Decrypt", command=self.decrypt_message).grid(row=5, column=3)

        tk.Label(self.right_frame, text="Decrypted message").grid(row=6, column=0, columnspan=4)
        self.decrypted_msg = tk.Text(self.right_frame, height=5, width=40)
        self.decrypted_msg.grid(row=7, column=0, columnspan=4)
        tk.Button(self.right_frame, text="Save", command=self.save_decrypted).grid(row=8, column=3)

    def generate_keys(self):
        p, alpha, beta, a = generate_keys()
        self.p_entry.delete(0, tk.END)
        self.alpha_entry.delete(0, tk.END)
        self.beta_entry.delete(0, tk.END)
        self.p_dec_entry.delete(0, tk.END)
        self.a_entry.delete(0, tk.END)
        self.y1_entry.delete(0, tk.END)

        self.p_entry.insert(0, str(p))
        self.alpha_entry.insert(0, str(alpha))
        self.beta_entry.insert(0, str(beta))
        self.p_dec_entry.insert(0, str(p))
        self.a_entry.insert(0, str(a))

    def import_original_file(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, 'r') as f:
                self.original_msg.delete("1.0", tk.END)
                self.original_msg.insert(tk.END, f.read())

    def encrypt_message(self):
        try:
            p = int(self.p_entry.get())
            alpha = int(self.alpha_entry.get())
            beta = int(self.beta_entry.get())
            message = self.original_msg.get("1.0", tk.END).strip()
            y1, y2 = encrypt(p, alpha, beta, message)

            self.encrypted_msg.delete("1.0", tk.END)
            self.encrypted_msg.insert(tk.END, f"{y1};{' '.join(map(str, y2))}")

            self.y1_entry.delete(0, tk.END)
            self.y1_entry.insert(0, str(y1))
            self.encrypted_input.delete("1.0", tk.END)
            self.encrypted_input.insert(tk.END, ' '.join(map(str, y2)))
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def import_encrypted_file(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, 'r') as f:
                data = f.read().strip()
                if ';' in data:
                    y1_part, y2_part = data.split(';')
                    self.y1_entry.delete(0, tk.END)
                    self.y1_entry.insert(0, y1_part.strip())
                    self.encrypted_input.delete("1.0", tk.END)
                    self.encrypted_input.insert(tk.END, y2_part.strip())
                else:
                    messagebox.showerror("Lỗi", "Dữ liệu sai định dạng! (thiếu dấu chấm phẩy)")

    def decrypt_message(self):
        try:
            p = int(self.p_dec_entry.get())
            a = int(self.a_entry.get())
            y1 = int(self.y1_entry.get())
            y2_raw = self.encrypted_input.get("1.0", tk.END).strip()
            y2 = list(map(int, y2_raw.strip().split()))
            result = decrypt(p, a, y1, y2)
            self.decrypted_msg.delete("1.0", tk.END)
            self.decrypted_msg.insert(tk.END, result)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_encrypted(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, 'w') as f:
                f.write(self.encrypted_msg.get("1.0", tk.END))

    def save_decrypted(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt")
        if path:
            with open(path, 'w') as f:
                f.write(self.decrypted_msg.get("1.0", tk.END))

    def clear_all(self):
        for widget in [self.p_entry, self.alpha_entry, self.beta_entry, self.p_dec_entry, self.a_entry, self.y1_entry]:
            widget.delete(0, tk.END)
        for text_widget in [self.original_msg, self.encrypted_msg, self.encrypted_input, self.decrypted_msg]:
            text_widget.delete("1.0", tk.END)

if __name__ == '__main__':
    root = tk.Tk()
    app = ElgamalApp(root)
    root.mainloop()
