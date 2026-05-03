import tkinter as tk
from tkinter import scrolledtext
import time
import math
import random
import threading

def gcd(a, b):
    while b: a, b = b, a % b
    return a

def is_prime(n):
    if n < 2: return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0: return False
    return True

def generate_prime(bits):
   
    while True:
        p = random.getrandbits(bits)
        p |= (1 << (bits - 1)) | 1
        if is_prime(p): return p

class AdvancedRSAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("RSA ՖԱԿՏՈՐԻԶԱՑԻԱ")
        self.root.geometry("850x900")
        self.root.configure(bg="#0d1117") 
        
        self.running = False
        self.stop_requested = False
        
        tk.Label(root, text="RSA ՖԱԿՏՈՐԻԶԱՑԻԱ (Pollard's rho)", 
                 fg="#58a6ff", bg="#0d1117", font=("Consolas", 18, "bold")).pack(pady=20)
        
        btn_frame = tk.Frame(root, bg="#0d1117")
        btn_frame.pack(pady=5)

        self.start_btn = tk.Button(btn_frame, text="[ ՍԿՍԵԼ ԹԵՍՏԸ ]", command=self.start_sim, 
                                   bg="#238636", fg="white", font=("Consolas", 12, "bold"), bd=0, padx=25, pady=12, cursor="hand2")
        self.start_btn.pack(side=tk.LEFT, padx=10)

        self.stop_btn = tk.Button(btn_frame, text="[ ԿԱՆԳՆԵՑՆԵԼ ]", command=self.stop_sim, 
                                  bg="#da3633", fg="white", font=("Consolas", 12, "bold"), bd=0, padx=25, pady=12, cursor="hand2", state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=10)
        
        self.log_area = scrolledtext.ScrolledText(root, bg="#161b22", fg="#c9d1d9", 
                                                 font=("Consolas", 11), height=25, bd=1, padx=15, pady=15, relief="flat")
        self.log_area.pack(padx=20, pady=15, fill=tk.BOTH, expand=True)
        
        self.log_area.tag_config("info", foreground="#58a6ff")
        self.log_area.tag_config("success", foreground="#3fb950")
        self.log_area.tag_config("danger", foreground="#f85149", font=("Consolas", 11, "bold"))
        self.log_area.tag_config("warning", foreground="#d29922")
        self.log_area.tag_config("header", foreground="#ffffff", font=("Consolas", 12, "bold"))
        
        self.status_frame = tk.Frame(root, bg="#161b22", height=40)
        self.status_frame.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.status_lbl = tk.Label(self.status_frame, text="Սպասման վիճակ...", fg="#8b949e", bg="#161b22", 
                                   font=("Consolas", 11, "bold"), padx=20)
        self.status_lbl.pack(side=tk.LEFT, pady=8)

    def print_log(self, text, tag=None):
        self.root.after(0, lambda: self.log_area.insert(tk.END, text + "\n", tag))
        self.root.after(0, lambda: self.log_area.see(tk.END))

    def update_status_live(self, steps, elapsed):
        mins, secs = divmod(int(elapsed), 60)
        time_str = f"{mins:02d}:{secs:02d}"
        text = f"⚙ ՑԻԿԼԵՐ: {steps:,} | ⏱ ԱՆՑԱԾ ԺԱՄԱՆԱԿ: {time_str}"
        self.root.after(0, lambda: self.status_lbl.config(text=text, fg="#3fb950"))

    def stop_sim(self):
        self.stop_requested = True
        self.print_log("\n🛑 ԳՈՐԾՈՂՈՒԹՅՈՒՆԸ ԴԱԴԱՐԵՑՎԵՑ ՕԳՏԱՏԻՐՈՋ ԿՈՂՄԻՑ:", "danger")

    def pollard_rho_logic(self, n, step_start_time):
        if n % 2 == 0: return 2
        x = 2; y = 2; d = 1; c = 1  
        f = lambda x: (pow(x, 2, n) + c) % n
        
        steps = 0
        warning_sent = False
        
        while d == 1:
            if self.stop_requested: return None
            x = f(x)
            y = f(f(y))
            d = gcd(abs(x - y), n)
            steps += 1
            
            if steps % 1000000 == 0:
                elapsed_now = time.time() - step_start_time
                self.update_status_live(steps, elapsed_now)
                
                # 10 րոպեի զգուշացում
                if elapsed_now > 600 and not warning_sent:
                    self.print_log("Անցել է 10 րոպե, դեռ որոնվում է:", "danger")
                    warning_sent = True

            if d == n: return None
        return d

    def start_sim(self):
        if self.running: return
        self.running = True
        self.stop_requested = False
        self.start_btn.config(state=tk.DISABLED, bg="#4b535d")
        self.stop_btn.config(state=tk.NORMAL)
        self.log_area.delete(1.0, tk.END)
        
        self.print_log("=== Pollard's Rho ===", "header")
        self.print_log("Հետազոտվում է հաշվարկային ժամանակի աճը կախված թվի երկարությունից\n", "info")
        
        threading.Thread(target=self.run_logic, daemon=True).start()

    def run_logic(self):
        bit_lengths = [80, 88, 94, 100, 104, 110, 114, 118] 
        
        for bits in bit_lengths:
            if self.stop_requested: break
            
            half = bits // 2
            p = generate_prime(half)
            q = generate_prime(half)
            n = p * q
            
            self.print_log(f"▶ Թիրախ՝ {bits} ԲԻԹ", "info")
            self.print_log(f"n = {n}")
            
            step_start = time.time()
            factor = self.pollard_rho_logic(n, step_start)
            elapsed = time.time() - step_start
            
            if factor is None: 
                if not self.stop_requested:
                    self.print_log("❌ Տվյալ թվի համար լուծում չգտնվեց:", "danger")
                continue
                
            mins, secs = divmod(int(elapsed), 60)
            time_display = f"{mins} րոպե {secs} վայրկյան" if mins > 0 else f"{elapsed:.2f} վայրկյան"

            self.print_log(f"✔ ԿՈՏՐՎԵՑ {time_display}ում:", "success")
            self.print_log(f"   └ Արտադրիչ p = {factor}")
            self.print_log("-" * 65)
            
        self.print_log("\n✅ ՓՈՐՁԱՐԿՈՒՄՆ ԱՎԱՐՏՎԵՑ", "success")
        self.root.after(0, lambda: self.status_lbl.config(text="Ավարտված է:", fg="#8b949e"))
        self.root.after(0, lambda: self.start_btn.config(state=tk.NORMAL, bg="#238636"))
        self.root.after(0, lambda: self.stop_btn.config(state=tk.DISABLED))
        self.running = False

if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedRSAApp(root)
    root.mainloop()