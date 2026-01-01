import customtkinter as ctk
from checker import check_domain_availability
import threading
import time
from concurrent.futures import ThreadPoolExecutor

class DomainCheckerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        
        self.title("Domain Sniper v1.0 - Multi-Threaded")
        self.geometry("900x700")
        
        # Tema ve Renk Paleti
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.bg_color = "#1a1a1a"
        self.card_color = "#252525"
        self.accent_color = "#3b82f6"
        self.success_color = "#10b981"
        self.error_color = "#ef4444"
        self.text_secondary = "#a0a0a0"

        self.configure(fg_color=self.bg_color)
        
        # Thread Yönetimi
        self.executor = None
        self.processed_count = 0
        self.total_count = 0
        self.is_running = False

        # Grid 
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # HEADER
        self.header_frame = ctk.CTkFrame(self, fg_color=self.card_color, height=80, corner_radius=0)
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        self.header_frame.grid_columnconfigure(0, weight=1)
        
        self.title_label = ctk.CTkLabel(
            self.header_frame, 
            text="DOMAIN CHECKER", 
            font=ctk.CTkFont(family="Inter", size=28, weight="bold"),
            text_color=self.accent_color
        )
        self.title_label.grid(row=0, column=0, padx=30, pady=(20, 5), sticky="w")
        
        self.subtitle_label = ctk.CTkLabel(
            self.header_frame, 
            text="Professional Multi-Threaded Availability Intelligence", 
            font=ctk.CTkFont(size=13),
            text_color=self.text_secondary
        )
        self.subtitle_label.grid(row=1, column=0, padx=30, pady=(0, 20), sticky="w")

        # MAIN 
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.grid(row=1, column=0, sticky="nsew", padx=30, pady=20)
        self.main_container.grid_columnconfigure(0, weight=3)
        self.main_container.grid_columnconfigure(1, weight=7)
        self.main_container.grid_rowconfigure(0, weight=1)

        #  Input - Controls
        self.left_panel = ctk.CTkFrame(self.main_container, fg_color=self.card_color, corner_radius=15)
        self.left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.left_panel.grid_columnconfigure(0, weight=1)
        self.left_panel.grid_rowconfigure(1, weight=1)

        self.input_title = ctk.CTkLabel(self.left_panel, text="Domain Listesi", font=ctk.CTkFont(size=16, weight="bold"))
        self.input_title.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        self.input_textbox = ctk.CTkTextbox(
            self.left_panel, 
            fg_color="#1e1e1e", 
            border_color="#333", 
            border_width=1,
            corner_radius=10,
            font=ctk.CTkFont(family="Consolas", size=13)
        )
        self.input_textbox.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        # Control Buttons
        self.btn_frame = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        self.btn_frame.grid(row=2, column=0, padx=20, pady=20, sticky="ew")
        
        self.start_btn = ctk.CTkButton(
            self.btn_frame, 
            text="Hızlı Sorgulamayı Başlat", 
            command=self.handle_start,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color=self.accent_color,
            hover_color="#2563eb"
        )
        self.start_btn.pack(side="top", fill="x", pady=(0, 10))

        self.stop_btn = ctk.CTkButton(
            self.btn_frame, 
            text="Durdur", 
            command=self.handle_stop,
            fg_color=self.error_color,
            hover_color="#dc2626",
            height=35,
            state="disabled"
        )
        self.stop_btn.pack(side="top", fill="x", pady=(0, 10))

        self.clear_btn = ctk.CTkButton(
            self.btn_frame, 
            text="Listeyi Temizle", 
            command=self.handle_clear,
            fg_color="#333",
            hover_color="#444",
            height=35
        )
        self.clear_btn.pack(side="top", fill="x", pady=(0, 10))

        self.export_btn = ctk.CTkButton(
            self.btn_frame, 
            text="Sonuçları Kaydet (.txt)", 
            command=self.handle_export,
            fg_color="#1e293b",
            hover_color="#334155",
            height=35
        )
        self.export_btn.pack(side="top", fill="x")

        # Results
        self.right_panel = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.right_panel.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
        self.right_panel.grid_columnconfigure(0, weight=1)
        self.right_panel.grid_columnconfigure(1, weight=1)
        self.right_panel.grid_rowconfigure(1, weight=1)

        # Available Box
        self.available_card = ctk.CTkFrame(self.right_panel, fg_color=self.card_color, corner_radius=15)
        self.available_card.grid(row=0, column=0, rowspan=2, sticky="nsew", padx=(0, 5))
        self.available_card.grid_columnconfigure(0, weight=1)
        self.available_card.grid_rowconfigure(1, weight=1)

        self.avail_header = ctk.CTkLabel(self.available_card, text="✔️ BOŞTA OLANLAR", text_color=self.success_color, font=ctk.CTkFont(size=14, weight="bold"))
        self.avail_header.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        self.avail_text = ctk.CTkTextbox(self.available_card, fg_color="#1e1e1e", state="disabled", text_color=self.success_color, corner_radius=10)
        self.avail_text.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="nsew")

        # Taken Box
        self.taken_card = ctk.CTkFrame(self.right_panel, fg_color=self.card_color, corner_radius=15)
        self.taken_card.grid(row=0, column=1, rowspan=2, sticky="nsew", padx=(5, 0))
        self.taken_card.grid_columnconfigure(0, weight=1)
        self.taken_card.grid_rowconfigure(1, weight=1)

        self.taken_header = ctk.CTkLabel(self.taken_card, text="X KULLANIMDA", text_color=self.error_color, font=ctk.CTkFont(size=14, weight="bold"))
        self.taken_header.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")

        self.taken_text = ctk.CTkTextbox(self.taken_card, fg_color="#1e1e1e", state="disabled", text_color="#d1d1d1", corner_radius=10)
        self.taken_text.grid(row=1, column=0, padx=15, pady=(0, 15), sticky="nsew")

        # --- FOOTER / PROGRESS ---
        self.status_bar = ctk.CTkFrame(self, fg_color=self.card_color, height=40, corner_radius=0)
        self.status_bar.grid(row=2, column=0, sticky="ew")
        
        self.progress_bar = ctk.CTkProgressBar(self.status_bar, height=2, fg_color="#333", progress_color=self.accent_color)
        self.progress_bar.set(0)
        self.progress_bar.pack(side="top", fill="x")
        
        self.status_label = ctk.CTkLabel(self.status_bar, text="Hazır", font=ctk.CTkFont(size=12), text_color=self.text_secondary)
        self.status_label.pack(side="left", padx=30, pady=10)

        self.stats_frame = ctk.CTkFrame(self.status_bar, fg_color="transparent")
        self.stats_frame.pack(side="right", padx=30)

        self.total_lbl = ctk.CTkLabel(self.stats_frame, text="Toplam: 0", font=ctk.CTkFont(size=12), text_color=self.text_secondary)
        self.total_lbl.pack(side="left", padx=10)

        self.done_lbl = ctk.CTkLabel(self.stats_frame, text="Tamamlanan: 0", font=ctk.CTkFont(size=12), text_color=self.success_color)
        self.done_lbl.pack(side="left", padx=10)

        self.rem_lbl = ctk.CTkLabel(self.stats_frame, text="Kalan: 0", font=ctk.CTkFont(size=12), text_color=self.accent_color)
        self.rem_lbl.pack(side="left", padx=10)

    def handle_start(self):
        if self.is_running:
            return

        try:
            raw_text = self.input_textbox.get("1.0", "end")
            domains = [d.strip() for d in raw_text.split('\n') if d.strip()]
        except Exception:
            return
        
        if not domains:
            return

        self.is_running = True
        self.processed_count = 0
        self.total_count = len(domains)
        
        self.start_btn.configure(state="disabled", text="Sorgulanıyor...")
        self.stop_btn.configure(state="normal")
        self.status_label.configure(text="Hızlı sorgulama modunda çalışıyor (10 Thread)...")
        
        self.total_lbl.configure(text=f"Toplam: {self.total_count}")
        self.done_lbl.configure(text="Tamamlanan: 0")
        self.rem_lbl.configure(text=f"Kalan: {self.total_count}")
        self.progress_bar.set(0)
        
        for widget in [self.avail_text, self.taken_text]:
            widget.configure(state="normal")
            widget.delete("1.0", "end")
            widget.configure(state="disabled")

       
        self.executor = ThreadPoolExecutor(max_workers=5)
        
        # Arka planda başlatan bir thread daha
        threading.Thread(target=self.dispatch_tasks, args=(domains,), daemon=True).start()

    def dispatch_tasks(self, domains):
        for domain in domains:
            if not self.is_running:
                break
            self.executor.submit(self.check_single_domain, domain)
            time.sleep(0.2) 
        
        self.executor.shutdown(wait=False)

    def check_single_domain(self, domain):
        if not self.is_running:
            return
            
        status, msg = check_domain_availability(domain)
        self.after(0, self.update_result_ui, domain, status, msg)

    def update_result_ui(self, domain, status, msg):
        if not self.is_running:
            return

        self.processed_count += 1
        
        # UI Güncellemeleri
        progress = self.processed_count / self.total_count
        self.progress_bar.set(progress)
        self.done_lbl.configure(text=f"Tamamlanan: {self.processed_count}")
        self.rem_lbl.configure(text=f"Kalan: {self.total_count - self.processed_count}")
        self.status_label.configure(text=f"Sonuçlandı: {domain}")

        if status is True:
            target = self.avail_text
            entry = f"✔️ {domain}\n"
        else:
            target = self.taken_text
            entry = f"❌ {domain}\n"

        target.configure(state="normal")
        target.insert("end", entry)
        target.see("end")
        target.configure(state="disabled")

        if self.processed_count >= self.total_count:
            self.finish_process()

    def handle_stop(self):
        self.is_running = False
        if self.executor:
            self.executor.shutdown(wait=False, cancel_futures=True)
        self.finish_process("İşlem durduruldu.")

    def finish_process(self, custom_msg=None):
        self.is_running = False
        self.start_btn.configure(state="normal", text="Hızlı Sorgulamayı Başlat")
        self.stop_btn.configure(state="disabled")
        self.status_label.configure(text=custom_msg if custom_msg else "Tüm sorgular tamamlandı.")
        self.progress_bar.set(1 if not custom_msg else self.progress_bar.get())

    def handle_export(self):
        from tkinter import filedialog
        import os

        # Verileri topla
        avail = self.avail_text.get("1.0", "end").strip()
        taken = self.taken_text.get("1.0", "end").strip()

        if not avail and not taken:
            self.status_label.configure(text="Kaydedilecek sonuç bulunamadı!")
            return

        # Boşta olanlar için dosya kaydetme diyaloğu
        if avail:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                initialfile="bosta_olanlar.txt",
                title="Boşta Olanları Kaydet",
                filetypes=[("Text files", "*.txt")]
            )
            if file_path:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(avail.replace("✔️ ", ""))
                self.status_label.configure(text=f"Boşta olanlar kaydedildi: {os.path.basename(file_path)}")

        # Dolu olanlar için dosya kaydetme diyaloğu
        if taken:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                initialfile="dolu_olanlar.txt",
                title="Kullanımda Olanları Kaydet",
                filetypes=[("Text files", "*.txt")]
            )
            if file_path:
                with open(file_path, "w", encoding="utf-8") as f:
                    # Emojileri temizleyerek kaydet (daha temiz bir liste için)
                    f.write(taken.replace("❌ ", ""))
                self.status_label.configure(text=f"Dolu olanlar kaydedildi: {os.path.basename(file_path)}")

    def handle_clear(self):
        self.input_textbox.delete("1.0", "end")
        self.status_label.configure(text="Liste temizlendi.")

if __name__ == "__main__":
    app = DomainCheckerApp()
    app.mainloop()
