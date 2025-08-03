import tkinter as tk
from tkinter import messagebox
import hashlib
import random

class ElGamal:
    def __init__(self, p, g):
        self.p = p
        self.g = g

    def modinv(self, a, m):
        g, x, y = self.egcd(a, m)
        if g != 1:
            raise Exception('modular inverse does not exist')
        else:
            return x % m

    def egcd(self, a, b):
        if a == 0:
            return (b, 0, 1)
        else:
            g, y, x = self.egcd(b % a, a)
            return (g, x - (b // a) * y, y)

    def keygen(self):
        x = random.randint(1, self.p - 2)
        y = pow(self.g, x, self.p)
        return (x, y)  # private, public

    def sign(self, m, x):
        h = int(hashlib.sha256(m.encode()).hexdigest(), 16) % (self.p - 1)
        while True:
            k = random.randint(1, self.p - 2)
            if self.egcd(k, self.p - 1)[0] == 1:
                break
        r = pow(self.g, k, self.p)
        s = (self.modinv(k, self.p - 1) * (h - x * r)) % (self.p - 1)
        return (r, s)

    def verify(self, m, r, s, y):
        h = int(hashlib.sha256(m.encode()).hexdigest(), 16) % (self.p - 1)
        v1 = (pow(y, r, self.p) * pow(r, s, self.p)) % self.p
        v2 = pow(self.g, h, self.p)
        return v1 == v2


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("ElGamal Digital Signature - Python")

        self.p = 30803  # số nguyên tố lớn
        self.g = 2      # phần tử sinh
        self.elgamal = ElGamal(self.p, self.g)
        self.x, self.y = self.elgamal.keygen()

        tk.Label(root, text="Nhập thông điệp:").pack()
        self.msg = tk.Text(root, height=5, width=60)
        self.msg.pack()

        self.sign_btn = tk.Button(root, text="Ký thông điệp", command=self.sign)
        self.sign_btn.pack(pady=5)

        self.output = tk.Text(root, height=5, width=60)
        self.output.pack()

        tk.Label(root, text="Nhập r, s để xác minh:").pack()
        self.r_entry = tk.Entry(root, width=30)
        self.r_entry.pack()
        self.s_entry = tk.Entry(root, width=30)
        self.s_entry.pack()

        self.verify_btn = tk.Button(root, text="Xác minh chữ ký", command=self.verify)
        self.verify_btn.pack(pady=5)

        self.result = tk.Label(root, text="", fg="blue")
        self.result.pack()

    def sign(self):
        m = self.msg.get("1.0", tk.END).strip()
        r, s = self.elgamal.sign(m, self.x)
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, f"Chữ ký:\nr = {r}\ns = {s}")
        self.r_entry.delete(0, tk.END)
        self.r_entry.insert(0, str(r))
        self.s_entry.delete(0, tk.END)
        self.s_entry.insert(0, str(s))

    def verify(self):
        m = self.msg.get("1.0", tk.END).strip()
        try:
            r = int(self.r_entry.get())
            s = int(self.s_entry.get())
            ok = self.elgamal.verify(m, r, s, self.y)
            self.result.config(text="✅ Hợp lệ" if ok else "❌ Không hợp lệ", fg="green" if ok else "red")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
