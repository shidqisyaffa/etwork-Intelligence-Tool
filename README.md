# Network Intelligence Tool - Pro Edition

Sebuah aplikasi desktop interaktif berbasis Python yang berguna untuk melakukan analisa jaringan secara mendalam dan cepat. Aplikasi ini dilengkapi dengan fungsionalitas monitoring dasar hingga audit keamanan jaringan tingkat lanjut, dirancang dengan antarmuka modern (Dark Mode) menggunakan `customtkinter`.

## Fitur Utama
- **DNS Lookup**: Mendapatkan IP Address dari sebuah *hostname* atau domain.
- **ICMP Ping**: Mengukur latensi dan respon paket ke *target*.
- **IP Geolocation**: Menampilkan lokasi (Kota, Negara, Koordinat) dan ISP (Internet Service Provider) menggunakan API publik (ip-api.com).
- **Security Scan (Port & Banner Grabbing)**: Memindai ketersediaan port secara asinkron menggunakan *ThreadPool* untuk kecepatan komputasi tinggi. Mengaktifkan fitur ambil *Banner* (informasi *header* aplikasi) dari port yang terbuka untuk identifikasi kerentanan CVE.
- **Route Trace (Traceroute)**: Melacak titik loncatan (*hop*) dalam rute jaringan menuju target secara berurutan.
- **Concurrency**: Mengeksekusi seluruh pengecekan jaringan pada *background thread* secara paralel untuk menjaga UI tetap responsif (bebas dari hambatan *Not Responding/Freeze*).
- **Modern Dashboard UI**: Tampilan estetik dengan sistem blok kartu (*Cards*), pemisahan fungsionalitas via menu *Tabs*, dan kemampuan monitoring proses log interaktif secara *real-time*.

## Struktur dan Penjelasan Fungsi Kode Pendukung

### 1. `main.py`
Merupakan titik balik atau *entry point* utama aplikasi dijalankan. File ini hanya bertugas menginisialisasi kelas (Class) `NetworkApp` yang dipanggil dari modul UI, guna memulai loop utama program. Pola rancang bangun ini menjaga kode tetap bersih, modular, dan rapi.

```python
from gui_interface import NetworkApp

def main():
    try:
        app = NetworkApp()
        app.mainloop() # Menjalankan loop antarmuka grafis
    except Exception as e:
        print(f"Failed to start application: {e}")

if __name__ == "__main__":
    main()
```

### 2. `gui_interface.py`
Modul *Frontend* (Antarmuka Pengguna) yang menyuguhkan integrasi grafis. Menggunakan `customtkinter`, *file* ini bertugas:
- **Perancangan Visual**: Melukis rancangan grafis sistem Blok (*Dashboard, Security Scan, Route Trace*).
- **Tugas Asinkronus (Threading)**: Memulai tugas jaringan di luar core utama UI agar tidak *freeze*.

```python
# Memanggil fungsi analisis background di thread daemon (layar latar)
def start_analysis(self):
    target = self.entry_domain.get().strip()
    threading.Thread(target=self._background_analysis, args=(target,), daemon=True).start()
```

- **Keamanan Thread UI (Thread-Safe UI)**: Menyelaraskan teks log ke komponen UI memakai metode `.after()` (memecahkan kasus tabrakan intervensi akses UI pada multithreading).

```python
# Fungsi wrapper Thread-Safe agar worker thread dari backend dapat merubah Graphic/UI Label
def update_val_threadsafe(self, label_widget, new_value, color=None):
    def task():
        label_widget.configure(text=new_value)
        if color: 
            label_widget.configure(text_color=color)
    self.after(0, task) # Mendorong update agar dieksekusi di queue Main UI Thread 
```

### 3. `network_engine.py`
Merupakan modul *Backend* pengolah mesin utilitas OS dan jaringan secara modular:
- `ping`, `get_geolocation`, dll: Menjalankan pengeksekusian jaringan dengan terminal OS secara tertata & pendeteksian permintaan publik internet (*API JSON Request*).

```python
@staticmethod
def ping(ip: str) -> Dict[str, Any]:
    # Mendeteksi OS pengakses secara otomatis agar perintah komando CLI konsisten
    sys_os = platform.system().lower()
    ping_cmd = ['ping', '-n', '1', ip] if sys_os == 'windows' else ['ping', '-c', '1', ip]
    
    # Menjalankan utilitas console
    ping_process = subprocess.run(ping_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=5)
    # ... logika filter teks latency ...
```

- `scan_ports` & `grab_banner`: Pemindaian performa optimal komputasi tinggi dibantu *library* Python `concurrent.futures`.

```python
@staticmethod
def scan_ports(ip: str, callback: Callable) -> None:
    # Memindai berbagai network port target sekaligus (Parallel Concurrent Threads)
    with ThreadPoolExecutor(max_workers=len(NetworkEngine.COMMON_PORTS)) as executor:
        future_to_port = {
            # Execute scan_single_port parallel ke tiap target port ID 
            executor.submit(NetworkEngine.scan_single_port, ip, port, desc): port 
            for port, desc in NetworkEngine.COMMON_PORTS.items()
        }
```

### 4. `requirements.txt`
File penentu urutan *package requirement pip install*. Berisikan spesifikasi peredaran versi *library* pendukung:

```text
customtkinter      5.2.2
requests           2.33.1
... dan modul tambahan yang esensial.
```

## 🚀 Tutorial Persiapan & Menjalankan Program (Panduan Pemula)

Bagian ini disusun khusus bagi siapa pun (bahkan pemula) agar dapat menyiapkan environment, menjalankan program, dan menggunakan utilitas antarmukanya selayaknya sebuah tutorial praktis.

### Tahap 1: Persiapan Sistem
Sebelum bisa mengeksekusi *source code* aplikasi ini, pastikan komputer/laptop Anda telah memenuhi utilitas dasar berikut:
1. **Download & Install Python**:
   - Jika belum memiliki Python, kunjungi [python.org](https://www.python.org/downloads/) dan unduh (Kompabilitas disarankan minimal versi *3.8*).
   - **⚠️ PENTING (Untuk Windows)**: Pada tahapan awal *installer*, **wajib** mencentang kotak centang **"Add Python to PATH"** agar perintah `python` dan `pip` dikenali oleh sistem terminal komputer Anda.
2. **Siapkan File Proyek Ini**:
   - Pastikan seluruh himpunan *file* proyek ini diletakkan pada folder yang terpusat (contoh membuat map baru bernama `net_scanner` dan gabungkan semua *file* ke dalamnya).

### Tahap 2: Menyiapkan Virtual Area (Command Prompt / Terminal)
Arahkan jendela *Terminal* atau *Command Prompt* pada PC Anda agar berada masuk di dalam map / *directory* tempat instalasi modul diletakkan. Disarankan untuk memisahkan ekstensi Python dan file OS asil perihal menggunakan *Virtual Environment* (Venv):

1. **Perintah Membangun Lingkungan Virtual**:
   - Platform Windows: `python -m venv venv`
   - Platform Linux/Mac: `python3 -m venv venv`
2. **Perintah Mengaktifkan Lingkungan Virtual**:
   - Platform Windows: `venv\Scripts\activate`
   - Platform Linux/Mac: `source venv/bin/activate`
   > 👉 *(Jika berhasil aktif, akan terbentuk teks berawalan nama `(venv)` pada baris navigasi panel terminal Anda).*

### Tahap 3: Implementasi Modul Pendukung
Jalankan satu mantra baris perintah sederhana berikut untuk menyuntikkan semua pondasi eksternal (layar UI dan utilitas request) secara otomatis:
```bash
pip install -r requirements.txt
```

### Tahap 4: Mengoperasikan Aplikasi
Begitu pengunduhan beres, picu program Anda langsung untuk berjalan:
```bash
python main.py
```

### Panduan Menggunakan Fitur Scanning
1. **Mulai Penelusuran**: Setelah kotak *Graphical User Interface* (GUI) muncul, ketikkan sebuah nama alamat web (Domain), contoh: `github.com`, atau sebuah deretan IP rute Publik seperti `1.1.1.1` di kotak di bagian atas.
2. Tarik napas lalu ketuk tombol besar **"Analyze"** di bagian kanan kotak (atau tombol *Enter*).
3. **Memonitor Progres Real-Time (Tab Menu)**:
   - Anda sedang berada di tab default **"Dashboard"** yang seketika bereaksi menampakkan performa server *real-time* dan rincian lokasi Koordinat server dalam kartu cantik.
   - Pindahkan area fokus dengan mengklik judul tab **"Security Scan"**. Anda akan menyaksikan log pemindaian deteksi kerentanan yang berusaha menjebol pertahanan tiap blokir Port.
   - Klik ke kanan pada kotak **"Route Trace"**, dan Anda bisa melacak jejak lalu lintas *hop-to-hop* dari sistem Anda sebelum mendarat ke *server* tujuan!

## Mengatasi Kendala (Troubleshooting)
- **Status API Geolocation Tidak Ditemukan**: Hal ini biasa terjadi bila API `ip-api.com` berada pada zona limit permintaan per-menit (*Rate Limit*), atau karena target *hostname* jaringan internet tidak valid.
- **Traceroute Process Ilegal (Privilege)**: Pada *layer* distribusi unix (tertentu) eksekusi port / icmp mewajibkan pengguna mendapatkan prioritas pengembang *System Admin* setara Root atau kata awalan sakti *Sudo* (`sudo python main.py`).
- **Pesan Log 'No Banner Data / Timeout'**: Jangan langsung panik, ini berarti target sangat ketat pada keamanan siber! Seringkali terjadi ketika *Web Application Firewall* (WAF) dari sang target sukses menetralisir intrusi socket sehingga alat kita tidak diberi izin respons *Banner*.
