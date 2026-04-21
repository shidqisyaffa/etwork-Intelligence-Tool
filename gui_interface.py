"""
gui_interface.py
User Interface module for Network Intelligence Tool.
Implements the Dark Mode GUI using CustomTkinter and handles asynchronous UI updates.
"""
import customtkinter as ctk
import threading
from network_engine import NetworkEngine

class NetworkApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure Window
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")
        
        self.title("Network Intelligence Tool - Pro Edition")
        self.geometry("900x700")
        self.minsize(800, 600)
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        self._build_header()
        self._build_input_section()
        self._build_dashboard()

    def _build_header(self):
        self.header_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        
        title_label = ctk.CTkLabel(self.header_frame, text="Network Intelligence Tool", font=ctk.CTkFont(size=28, weight="bold"))
        title_label.pack()
        
        subtitle_label = ctk.CTkLabel(self.header_frame, text="Security Scanner | Banner Grabbing | Route Analysis", font=ctk.CTkFont(size=14), text_color="gray")
        subtitle_label.pack()

    def _build_input_section(self):
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.grid(row=1, column=0, padx=20, pady=10, sticky="ew")
        self.input_frame.grid_columnconfigure(0, weight=1)

        self.entry_domain = ctk.CTkEntry(self.input_frame, placeholder_text="Enter Domain or IP (e.g. example.com or 8.8.8.8)", height=40, font=ctk.CTkFont(size=14))
        self.entry_domain.grid(row=0, column=0, padx=(15, 10), pady=15, sticky="ew")
        self.entry_domain.bind("<Return>", lambda event: self.start_analysis())
        
        self.btn_analyze = ctk.CTkButton(self.input_frame, text="Analyze", height=40, font=ctk.CTkFont(size=15, weight="bold"), command=self.start_analysis)
        self.btn_analyze.grid(row=0, column=1, padx=(0, 15), pady=15)

        self.progress_bar = ctk.CTkProgressBar(self.input_frame, orientation="horizontal", mode="indeterminate")
        self.progress_bar.grid(row=1, column=0, columnspan=2, padx=15, pady=(0, 15), sticky="ew")
        self.progress_bar.set(0)

    def _build_dashboard(self):
        self.tabview = ctk.CTkTabview(self)
        self.tabview.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.tabview.add("Dashboard")
        self.tabview.add("Security Scan")
        self.tabview.add("Route Trace")

        self._setup_dashboard_tab()
        self._setup_security_scan_tab()
        self._setup_traceroute_tab()

    def _setup_dashboard_tab(self):
        tab = self.tabview.tab("Dashboard")
        tab.grid_columnconfigure((0, 1, 2), weight=1, uniform="group1")
        tab.grid_rowconfigure(0, weight=1)

        self.card1 = self.create_card(tab, "Network Info", 0)
        self.lbl_ip = self.add_card_info(self.card1, "IP Address", "-")
        self.lbl_host = self.add_card_info(self.card1, "Hostname", "-")
        
        self.card2 = self.create_card(tab, "Ping Status", 1)
        self.lbl_ping_res = self.add_card_info(self.card2, "Response", "-")
        self.lbl_latency = self.add_card_info(self.card2, "Details", "-")

        self.card3 = self.create_card(tab, "Geolocation", 2)
        self.lbl_country = self.add_card_info(self.card3, "Country", "-")
        self.lbl_city = self.add_card_info(self.card3, "City", "-")
        self.lbl_isp = self.add_card_info(self.card3, "ISP", "-")
        self.lbl_coords = self.add_card_info(self.card3, "Coords", "-")

    def _setup_security_scan_tab(self):
        tab = self.tabview.tab("Security Scan")
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(2, weight=1) # The textbox row will expand
        
        # Info
        info_text = "Memindai port-port krusial menggunakan metode asinkron komputasi tinggi (ThreadPool)."
        ctk.CTkLabel(tab, text=info_text, text_color="gray", justify="left").grid(row=0, column=0, padx=10, pady=(10, 0), sticky="w")
        
        # Security Tips
        tips_text = "💡 Security Tips: Banner Grabbing membaca header versi OS/Software server (seperti versi Nginx 1.14).\nIni merupakan langkah krusial dalam Audit karena peretas dapat mencocokkan versi lawas dengan daftar eksploitasi (CVE) yang ada."
        ctk.CTkLabel(tab, text=tips_text, text_color="#FFD700", justify="left", font=ctk.CTkFont(size=12, slant="italic")).grid(row=1, column=0, padx=10, pady=(5, 10), sticky="w")
        
        self.port_textbox = ctk.CTkTextbox(tab, state="disabled", font=ctk.CTkFont(family="Courier", size=13))
        self.port_textbox.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

    def _setup_traceroute_tab(self):
        tab = self.tabview.tab("Route Trace")
        tab.grid_columnconfigure(0, weight=1)
        tab.grid_rowconfigure(1, weight=1)
        
        info = "Melacak titik loncatan router secara berurutan. Hop timeout (*) menandakan routing tidak merespon paket ICMP."
        ctk.CTkLabel(tab, text=info, text_color="gray", justify="left").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        self.trace_textbox = ctk.CTkTextbox(tab, state="disabled", font=ctk.CTkFont(family="Courier", size=13))
        self.trace_textbox.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

    def create_card(self, parent, title, col):
        card = ctk.CTkFrame(parent, corner_radius=15)
        card.grid(row=0, column=col, padx=10, pady=10, sticky="n")
        
        title_lbl = ctk.CTkLabel(card, text=title, font=ctk.CTkFont(size=18, weight="bold"))
        title_lbl.pack(pady=(15, 10))
        
        divider = ctk.CTkFrame(card, height=2, fg_color="gray30")
        divider.pack(fill="x", padx=15, pady=(0, 15))
        return card

    def add_card_info(self, card, label_text, value_text):
        frame = ctk.CTkFrame(card, fg_color="transparent")
        frame.pack(fill="x", padx=15, pady=5)
        
        lbl = ctk.CTkLabel(frame, text=f"{label_text}:", font=ctk.CTkFont(size=13, weight="bold"), text_color="gray70")
        lbl.pack(anchor="w")
        
        val = ctk.CTkLabel(frame, text=value_text, font=ctk.CTkFont(size=14), wraplength=190, justify="left")
        val.pack(anchor="w")
        return val

    # ---- Methods safe for threads
    def append_textbox(self, textbox, text, color=None):
        """Thread-safe append text function."""
        def task():
            textbox.configure(state="normal")
            if color:
                textbox.tag_config(color, foreground=color)
                textbox.insert("end", text + "\n", color)
            else:
                textbox.insert("end", text + "\n")
            textbox.yview_moveto(1)
            textbox.configure(state="disabled")
        
        # Schedule on main thread
        self.after(0, task)

    def update_val_threadsafe(self, label_widget, new_value, color=None):
        def task():
            label_widget.configure(text=new_value)
            if color:
                label_widget.configure(text_color=color)
            else:
                label_widget.configure(text_color=["gray10", "gray90"])
        self.after(0, task)

    def reset_ui(self):
        fields = [self.lbl_ip, self.lbl_host, self.lbl_ping_res, self.lbl_latency, self.lbl_country, self.lbl_city, self.lbl_isp, self.lbl_coords]
        for field in fields:
            self.update_val_threadsafe(field, "-")
            
        def clear_texts():
            self.port_textbox.configure(state="normal")
            self.port_textbox.delete("0.0", "end")
            self.port_textbox.configure(state="disabled")
            
            self.trace_textbox.configure(state="normal")
            self.trace_textbox.delete("0.0", "end")
            self.trace_textbox.configure(state="disabled")
            
        self.after(0, clear_texts)

    # ---- Core Executor
    def start_analysis(self):
        target = self.entry_domain.get().strip()
        if not target:
            self.update_val_threadsafe(self.lbl_ip, "Error: Empty Input", "red")
            return

        self.reset_ui()
        self.btn_analyze.configure(state="disabled")
        self.progress_bar.start()
        self.tabview.set("Dashboard")
        
        # Execute in background DAEMON thread
        threading.Thread(target=self._background_analysis, args=(target,), daemon=True).start()

    def _background_analysis(self, target: str):
        dns_res = NetworkEngine.get_dns_info(target)
        if not dns_res["success"]:
            self.update_val_threadsafe(self.lbl_ip, dns_res["error"], "red")
            self.update_val_threadsafe(self.lbl_host, "Failed")
            self.after(0, self.stop_analysis)
            return
        
        ip_addr = dns_res["ip"]
        self.update_val_threadsafe(self.lbl_ip, ip_addr, "green")
        self.update_val_threadsafe(self.lbl_host, dns_res.get("hostname", target))

        # We start Ping, Geo, Port Scan, and Traceroute via Threads concurrently
        t_pinggeo = threading.Thread(target=self._task_ping_geo, args=(ip_addr,), daemon=True)
        t_portscan = threading.Thread(target=self._task_port_scan, args=(ip_addr,), daemon=True)
        t_trace = threading.Thread(target=self._task_traceroute, args=(ip_addr,), daemon=True)

        t_pinggeo.start()
        t_portscan.start()
        t_trace.start()

        # Wait for background tasks to finish
        t_pinggeo.join()
        t_portscan.join()
        t_trace.join()

        self.after(0, self.stop_analysis)

    def _task_ping_geo(self, ip_addr: str):
        ping_res = NetworkEngine.ping(ip_addr)
        if ping_res["success"]:
            self.update_val_threadsafe(self.lbl_ping_res, "Online", "green")
            self.update_val_threadsafe(self.lbl_latency, ping_res["latency"])
        else:
            self.update_val_threadsafe(self.lbl_ping_res, ping_res["error"], "red")
            self.update_val_threadsafe(self.lbl_latency, "No reply")

        geo_res = NetworkEngine.get_geolocation(ip_addr)
        if geo_res["success"]:
            d = geo_res["data"]
            self.update_val_threadsafe(self.lbl_country, d.get("country", "-"))
            self.update_val_threadsafe(self.lbl_city, d.get("city", "-"))
            self.update_val_threadsafe(self.lbl_isp, d.get("isp", "-"))
            self.update_val_threadsafe(self.lbl_coords, f"Lat: {d.get('lat')}\nLon: {d.get('lon')}")
        else:
            self.update_val_threadsafe(self.lbl_country, geo_res["error"], "red")

    def _task_port_scan(self, ip_addr: str):
        self.append_textbox(self.port_textbox, f"Memulai Security Scan cepat pada {ip_addr}...")
        self.append_textbox(self.port_textbox, "-"*65)
        
        def ui_callback(port, desc, status, banner):
            if port is None:
                self.append_textbox(self.port_textbox, "\n== Security Scan Selesai ==", color="#00ffcc")
            else:
                if status == "Open":
                    msg = f"[+] PORT {port:<4} ({desc})\n    Status : OPEN\n    Banner : {banner}\n"
                    self.append_textbox(self.port_textbox, msg, color="#00FF00")

        NetworkEngine.scan_ports(ip_addr, ui_callback)

    def _task_traceroute(self, ip_addr: str):
        self.append_textbox(self.trace_textbox, f"Melacak rute menuju {ip_addr}...\n", color="#FFD700")
        
        def ui_callback(line):
            self.append_textbox(self.trace_textbox, line, color="#FFD700")
            
        NetworkEngine.traceroute(ip_addr, ui_callback)

    def stop_analysis(self):
        self.progress_bar.stop()
        self.btn_analyze.configure(state="normal")
