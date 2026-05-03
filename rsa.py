import tkinter as tk
import random

def is_prime(n):
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def generate_prime():
    while True:
        p = random.randint(100000, 9999999)
        if is_prime(p): return p

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def extended_gcd(e, phi):
    d, old_d = 0, 1
    r, old_r = phi, e
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_d, d = d, old_d - q * d
    return old_d % phi

class RSATwoWayNetwork:
    def __init__(self, root):
        self.root = root
        self.root.title("RSA Public Key Infrastructure (PKI) - Full Simulation")
        self.root.geometry("1600x950")
        self.root.state('zoomed')
        self.root.configure(bg="#0d1117")
        
        self.alice = {'n': 0, 'e': 0, 'd': 0, 'ready': False, 'foreign_e': None, 'foreign_n': None}
        self.bob = {'n': 0, 'e': 0, 'd': 0, 'ready': False, 'foreign_e': None, 'foreign_n': None}
        self.keys_exchanged = False

        self.setup_ui()

    def setup_ui(self):
        self.top_frame = tk.Frame(self.root, bg="#161b22", pady=10, highlightbackground="#30363d", highlightthickness=1)
        self.top_frame.pack(fill=tk.X, padx=10, pady=10)

        
        self.btn_exchange = tk.Button(self.top_frame, text="[ ՔԱՅԼ 2 ] - ՓՈԽԱՆԱԿԵԼ ԲԱՑ ԲԱՆԱԼԻՆԵՐԸ ՑԱՆՑՈՎ", 
                              command=self.exchange_keys, bg="#4b535d", fg="white", disabledforeground="white", font=("Consolas", 12, "bold"), bd=0, padx=20, pady=10, state=tk.DISABLED, cursor="hand2")
        self.btn_exchange.pack(pady=5)

        self.main_area = tk.Frame(self.root, bg="#0d1117")
        self.main_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        self.alice_frame = self.create_browser(self.main_area, "ԱԼԻՍԱ", "https://secure.alice.local", "#58a6ff", "alice")
        self.alice_frame.pack(side=tk.LEFT, fill=tk.Y, expand=False)

        self.canvas_frame = tk.Frame(self.main_area, bg="#0d1117")
        self.canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10)
        tk.Label(self.canvas_frame, text="[ ԲԱՑ ՑԱՆՑ ]", fg="#8b949e", bg="#0d1117", font=("Consolas", 12, "bold")).pack(pady=5)
        self.canvas = tk.Canvas(self.canvas_frame, bg="#161b22", highlightbackground="#30363d", highlightthickness=1)
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.bob_frame = self.create_browser(self.main_area, "ԲՈԲ", "https://secure.bob.local", "#f85149", "bob")
        self.bob_frame.pack(side=tk.RIGHT, fill=tk.Y, expand=False)

    def create_browser(self, parent, title, url, color, owner):
        frame = tk.Frame(parent, bg="#161b22", width=420, highlightbackground="#30363d", highlightthickness=1)
        frame.pack_propagate(False)

        header = tk.Frame(frame, bg="#21262d", pady=5)
        header.pack(fill=tk.X)
        
        btns = tk.Frame(header, bg="#21262d")
        btns.pack(side=tk.LEFT, padx=10)
        tk.Canvas(btns, width=12, height=12, bg="#ff5f56", highlightthickness=0).pack(side=tk.LEFT, padx=2)
        tk.Canvas(btns, width=12, height=12, bg="#ffbd2e", highlightthickness=0).pack(side=tk.LEFT, padx=2)
        tk.Canvas(btns, width=12, height=12, bg="#27c93f", highlightthickness=0).pack(side=tk.LEFT, padx=2)

        tk.Label(header, text=url, bg="#0d1117", fg="#8b949e", font=("Consolas", 10), padx=10).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        tk.Label(frame, text=title, fg=color, bg="#161b22", font=("Consolas", 15, "bold")).pack(pady=10)

        btn_cmd = lambda o=owner: self.generate_for(o)
        tk.Button(frame, text=f"[ ՔԱՅԼ 1 ] ՍՏԵՂԾԵԼ ԻՄ ԲԱՆԱԼԻՆԵՐԸ", command=btn_cmd, bg="#238636", fg="white", font=("Consolas", 10, "bold"), bd=0, pady=5).pack(fill=tk.X, padx=15)

        keys_frame = tk.Frame(frame, bg="#0d1117", highlightbackground="#30363d", highlightthickness=1)
        keys_frame.pack(fill=tk.X, padx=15, pady=10)
        
        lbl_priv = tk.Label(keys_frame, text="Իմ գաղտնի բանալի: Սպասում է...", fg="#e3b341", bg="#0d1117", font=("Consolas", 8))
        lbl_priv.pack(anchor="w", padx=5, pady=2)
        lbl_pub = tk.Label(keys_frame, text="Իմ բաց բանալի: Սպասում է...", fg="#3fb950", bg="#0d1117", font=("Consolas", 8))
        lbl_pub.pack(anchor="w", padx=5, pady=2)
        lbl_foreign = tk.Label(keys_frame, text="Խոսակցի բաց բանալի: Չկա", fg="#f85149", bg="#0d1117", font=("Consolas", 8))
        lbl_foreign.pack(anchor="w", padx=5, pady=2)

        chat_box = tk.Text(frame, bg="#0d1117", fg="#c9d1d9", font=("Consolas", 10), bd=0, padx=10, pady=10, height=12)
        chat_box.pack(fill=tk.BOTH, expand=True, pady=5, padx=15)
        chat_box.config(state=tk.DISABLED)

        entry = tk.Entry(frame, font=("Consolas", 14), bg="#21262d", fg="white", insertbackground="white", bd=0)
        entry.pack(fill=tk.X, padx=15, pady=10, ipady=8)

        
        send_cmd = lambda o=owner: self.initiate_send(o)
        btn_send = tk.Button(frame, text="ԿՈԴԱՎՈՐԵԼ և ՈՒՂԱՐԿԵԼ >>", command=send_cmd, bg="#4b535d", fg="white", disabledforeground="white", font=("Consolas", 10, "bold"), bd=0, pady=8, state=tk.DISABLED)
        btn_send.pack(fill=tk.X, padx=15, pady=10)

        if owner == "alice":
            self.alice_lbl_priv = lbl_priv; self.alice_lbl_pub = lbl_pub; self.alice_lbl_for = lbl_foreign
            self.alice_chat = chat_box; self.alice_entry = entry; self.alice_btn_send = btn_send
        else:
            self.bob_lbl_priv = lbl_priv; self.bob_lbl_pub = lbl_pub; self.bob_lbl_for = lbl_foreign
            self.bob_chat = chat_box; self.bob_entry = entry; self.bob_btn_send = btn_send

        return frame

    def generate_for(self, owner):
        p, q = generate_prime(), generate_prime()
        while p == q: q = generate_prime()
        n = p * q
        phi = (p-1)*(q-1)
        e = 65537 if gcd(65537, phi) == 1 else 17
        d = extended_gcd(e, phi)

        if owner == "alice":
            self.alice['n'] = n
            self.alice['e'] = e
            self.alice['d'] = d
            self.alice['ready'] = True
            disp_d = str(d)
            if len(disp_d) > 20: disp_d = disp_d[:10] + "..." + disp_d[-5:]
            
            self.alice_lbl_priv.config(text=f"Իմ գաղտնի բանալի:\n d = {disp_d}")
            self.alice_lbl_pub.config(text=f"Իմ բաց բանալի: e = {e}\n         n = {n}")
            self.append_chat(self.alice_chat, "ՀԱՄԱԿԱՐԳ", "Բանալիները ստեղծված են։", "#8b949e")
            
            if self.keys_exchanged:
                self.btn_exchange.config(state=tk.NORMAL, bg="#d29922", fg="white")
                self.append_chat(self.alice_chat, "ՈՒՇԱԴՐՈՒԹՅՈՒՆ", "Նոր բանալի: Պահանջվում է կրկնակի փոխանակում:", "#d29922")
                
        else:
            self.bob['n'] = n
            self.bob['e'] = e
            self.bob['d'] = d
            self.bob['ready'] = True
            
            disp_d = str(d)
            if len(disp_d) > 20: disp_d = disp_d[:10] + "..." + disp_d[-5:]

            self.bob_lbl_priv.config(text=f"Իմ գաղտնի բանալի:\n d = {disp_d}")
            self.bob_lbl_pub.config(text=f"Իմ բաց բանալի: e = {e}\n         n = {n}")
            self.append_chat(self.bob_chat, "ՀԱՄԱԿԱՐԳ", "Բանալիները ստեղծված են։", "#8b949e")
            
            if self.keys_exchanged:
                self.btn_exchange.config(state=tk.NORMAL, bg="#d29922", fg="white")
                self.append_chat(self.bob_chat, "ՈՒՇԱԴՐՈՒԹՅՈՒՆ", "Նոր բանալի: Պահանջվում է կրկնակի փոխանակում:", "#d29922")

        if self.alice['ready'] and self.bob['ready'] and not self.keys_exchanged:
            self.btn_exchange.config(state=tk.NORMAL, bg="#d29922", fg="white")

    def exchange_keys(self):
        
        self.btn_exchange.config(state=tk.DISABLED, bg="#4b535d", fg="white")
        self.canvas.delete("all")
        w, h = self.canvas.winfo_width(), self.canvas.winfo_height()

        txt_a = self.canvas.create_text(50, h/2 - 30, text=f"Alice PubKey\n(e={self.alice['e']}, n=...{str(self.alice['n'])[-5:]})", fill="#58a6ff", font=("Consolas", 10, "bold"))
        self.move_to(txt_a, w-50, h/2 - 30, lambda: self.finish_exchange_a(txt_a))

        txt_b = self.canvas.create_text(w-50, h/2 + 30, text=f"Bob PubKey\n(e={self.bob['e']}, n=...{str(self.bob['n'])[-5:]})", fill="#f85149", font=("Consolas", 10, "bold"))
        self.move_to(txt_b, 50, h/2 + 30, lambda: self.finish_exchange_b(txt_b))

    def finish_exchange_a(self, obj):
        self.canvas.delete(obj)
        self.bob_lbl_for.config(text=f"Խոսակցի բաց բանալի (Ալիսա):\n e = {self.alice['e']}\n n = {self.alice['n']}", fg="#58a6ff")

    def finish_exchange_b(self, obj):
        self.canvas.delete(obj)
        self.alice_lbl_for.config(text=f"Խոսակցի բաց բանալի (Բոբ):\n e = {self.bob['e']}\n n = {self.bob['n']}", fg="#f85149")
        
        self.alice['foreign_e'] = self.bob['e']
        self.alice['foreign_n'] = self.bob['n']
        self.bob['foreign_e'] = self.alice['e']
        self.bob['foreign_n'] = self.alice['n']
        
        self.keys_exchanged = True
        
       
        self.alice_btn_send.config(state=tk.NORMAL, bg="#1f6feb", fg="white")
        self.bob_btn_send.config(state=tk.NORMAL, bg="#1f6feb", fg="white")
        self.canvas.create_text(self.canvas.winfo_width()/2, self.canvas.winfo_height()/2, text="ԲԱՆԱԼԻՆԵՐԸ ՀԱՋՈՂՈՒԹՅԱՄԲ ՓՈԽԱՆԱԿՎԵՑԻՆ", fill="#3fb950", font=("Consolas", 14, "bold"))

    def append_chat(self, chat_box, sender, msg, color):
        chat_box.config(state=tk.NORMAL)
        chat_box.insert(tk.END, f"[{sender}]\n", "sender")
        chat_box.insert(tk.END, f"> {msg}\n\n", color)
        chat_box.tag_config("sender", font=("Consolas", 9, "bold"), foreground="#8b949e")
        chat_box.tag_config(color, foreground=color)
        chat_box.see(tk.END)
        chat_box.config(state=tk.DISABLED)

    def initiate_send(self, sender):
        if sender == "alice":
            msg = self.alice_entry.get()
            if not msg: return
            self.alice_entry.delete(0, tk.END)
            self.append_chat(self.alice_chat, "ԵՍ", msg, "#c9d1d9")
            
            target_e, target_n = self.alice['foreign_e'], self.alice['foreign_n']
            self.process_message(msg, "alice", target_e, target_n)
        else:
            msg = self.bob_entry.get()
            if not msg: return
            self.bob_entry.delete(0, tk.END)
            self.append_chat(self.bob_chat, "ԵՍ", msg, "#c9d1d9")
            
            target_e, target_n = self.bob['foreign_e'], self.bob['foreign_n']
            self.process_message(msg, "bob", target_e, target_n)

    def process_message(self, msg, sender, target_e, target_n):
        self.canvas.delete("all")
        
       
        self.alice_btn_send.config(state=tk.DISABLED, bg="#4b535d", fg="white")
        self.bob_btn_send.config(state=tk.DISABLED, bg="#4b535d", fg="white")
        
        self.current_cipher = []
        self.animate_transmission(msg, 0, sender, target_e, target_n)

    def animate_transmission(self, msg, i, sender, target_e, target_n):
        if i < len(msg):
            char = msg[i]
            m = ord(char)
            c = pow(m, target_e, target_n)
            self.current_cipher.append(c)

            w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
            
            if sender == "alice":
                start_x, end_x = 50, w - 50
                color = "#58a6ff"
            else:
                start_x, end_x = w - 50, 50
                color = "#f85149"

            display_c = str(c)
            if len(display_c) > 10:
                display_c = display_c[:4] + "..." + display_c[-3:]

            obj = self.canvas.create_text(start_x, h/2, text=display_c, fill=color, font=("Consolas", 14, "bold"))
            formula_obj = self.canvas.create_text(w/2, h/2 - 30, text=f"Կոդավորում: m^{target_e} mod n", fill="#8b949e", font=("Consolas", 10))

            self.move_to(obj, end_x, h/2, lambda: self.finish_char(obj, formula_obj, msg, i, sender, target_e, target_n))
        else:
            receiver = "bob" if sender == "alice" else "alice"
            
            self.start_decryption_animation(self.current_cipher, 0, receiver, [], msg)

    def finish_char(self, obj, f_obj, msg, i, sender, target_e, target_n):
        self.canvas.delete(obj)
        self.canvas.delete(f_obj)
        self.animate_transmission(msg, i + 1, sender, target_e, target_n)

    def start_decryption_animation(self, ciphers, i, receiver, decrypted_chars, original_msg):
        if i < len(ciphers):
            c = ciphers[i]
            w, h = self.canvas.winfo_width(), self.canvas.winfo_height()
            
            if receiver == "bob":
                d, n = self.bob['d'], self.bob['n']
                x_pos = w - 180
                color = "#3fb950"
            else:
                d, n = self.alice['d'], self.alice['n']
                x_pos = 180
                color = "#3fb950"

            m = pow(c, d, n)
            
            try:
                if 0 <= m <= 1114111: 
                    char = chr(m)
                else:
                    char = "☒" 
            except:
                char = "☒"
                
            decrypted_chars.append(char)

            display_c = str(c)
            if len(display_c) > 8: display_c = display_c[:3] + ".." + display_c[-2:]
            
            display_m = str(m)
            if len(display_m) > 6: display_m = display_m[:3] + ".." + display_m[-2:]
            
            formula = f"Վերծանում իմ գաղտնի բանալիով:\n{display_c}^d mod n = {display_m} ('{char}')"
            f_obj = self.canvas.create_text(x_pos, h/2 + 50, text=formula, fill=color, font=("Consolas", 11, "bold"), justify=tk.CENTER)

            self.root.after(1000, lambda: self.finish_dec_char(f_obj, ciphers, i, receiver, decrypted_chars, original_msg))
        else:
            final = "".join(decrypted_chars)
            is_success = (final == original_msg)
            
            if receiver == "bob":
                if is_success:
                    self.append_chat(self.bob_chat, "ԱԼԻՍԱ (Վերծանված)", final, "#58a6ff")
                else:
                    self.append_chat(self.bob_chat, "ԱԼԻՍԱ (ՍԽԱԼ ՎԵՐԾԱՆՈՒՄ)", final, "#f85149")
                    self.append_chat(self.bob_chat, "ՀԱՄԱԿԱՐԳԱՅԻՆ ՍԽԱԼ", "Բանալիների անհամապատասխանություն:", "#f85149")
            else:
                if is_success:
                    self.append_chat(self.alice_chat, "ԲՈԲ (Վերծանված)", final, "#f85149")
                else:
                    self.append_chat(self.alice_chat, "ԲՈԲ (ՍԽԱԼ ՎԵՐԾԱՆՈՒՄ)", final, "#f85149")
                    self.append_chat(self.alice_chat, "ՀԱՄԱԿԱՐԳԱՅԻՆ ՍԽԱԼ", "Բանալիների անհամապատասխանություն:", "#f85149")

            
            self.alice_btn_send.config(state=tk.NORMAL, bg="#1f6feb", fg="white")
            self.bob_btn_send.config(state=tk.NORMAL, bg="#1f6feb", fg="white")

    def finish_dec_char(self, f_obj, ciphers, i, receiver, decrypted_chars, original_msg):
        self.canvas.delete(f_obj)
        self.start_decryption_animation(ciphers, i + 1, receiver, decrypted_chars, original_msg)

    def move_to(self, obj, target_x, target_y, callback):
        curr_x, curr_y = self.canvas.coords(obj)
        steps = 15
        dx = (target_x - curr_x) / steps
        dy = (target_y - curr_y) / steps
        def step(n):
            if n > 0:
                self.canvas.move(obj, dx, dy)
                self.root.after(15, lambda: step(n-1))
            else: callback()
        step(steps)

if __name__ == "__main__":
    root = tk.Tk()
    app = RSATwoWayNetwork(root)
    root.mainloop()