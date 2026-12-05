import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Manajemen Data Buku")
root.geometry("1300x700")
root.configure(bg="#2c3e50")

data_buku = []
selected_index = None

# ================= HEADER ATAS =================
header = tk.Frame(root, bg="white", height=70)
header.pack(fill="x", padx=20, pady=15)

tk.Label(header, text="📚 Manajemen Data Buku",
         font=("Segoe UI", 18, "bold"),
         bg="white", fg="#2c3e50").pack(anchor="w", padx=20, pady=(10, 0))

tk.Label(header, text="Sistem Informasi Perpustakaan Digital",
         font=("Segoe UI", 9),
         bg="white", fg="gray").pack(anchor="w", padx=20)


container = tk.Frame(root, bg="#2c3e50")
container.pack(fill="both", expand=True, padx=20, pady=10)

# ================= FORM KIRI =================
form_card = tk.Frame(container, bg="white")
form_card.pack(side="left", fill="both", expand=True, padx=(0, 10))

tk.Label(form_card, text="✏ Form Input Data Buku",
         bg="#4e73df", fg="white",
         font=("Segoe UI", 11, "bold"),
         pady=10).pack(fill="x")

form = tk.Frame(form_card, bg="white")
form.pack(padx=25, pady=20, fill="both", expand=True)

# Judul
tk.Label(form, text="Judul Buku *", bg="white").grid(row=0, column=0, sticky="w")
entry_judul = tk.Entry(form, relief="solid", bd=1)
entry_judul.grid(row=1, column=0, columnspan=2, sticky="ew", pady=5)

# Penulis
tk.Label(form, text="Penulis *", bg="white").grid(row=2, column=0, sticky="w")
entry_penulis = tk.Entry(form, relief="solid", bd=1)
entry_penulis.grid(row=3, column=0, columnspan=2, sticky="ew", pady=5)

# Penerbit & Tahun
tk.Label(form, text="Penerbit", bg="white").grid(row=4, column=0, sticky="w")
entry_penerbit = tk.Entry(form, relief="solid", bd=1)
entry_penerbit.grid(row=5, column=0, sticky="ew", pady=5, padx=(0, 10))

tk.Label(form, text="Tahun Terbit", bg="white").grid(row=4, column=1, sticky="w")
entry_tahun = tk.Entry(form, relief="solid", bd=1)
entry_tahun.grid(row=5, column=1, sticky="ew", pady=5)

# Kategori
tk.Label(form, text="Kategori *", bg="white").grid(row=6, column=0, sticky="w")
combo_kategori = ttk.Combobox(form,
                              values=["Fiksi", "Teknologi", "Pendidikan", "Sejarah"],
                              state="readonly")
combo_kategori.grid(row=7, column=0, columnspan=2, sticky="ew", pady=5)
combo_kategori.set("-- Pilih Kategori --")

# Kondisi
tk.Label(form, text="Kondisi Buku *", bg="white").grid(row=8, column=0, sticky="w")
kondisi_var = tk.StringVar()
frame_kondisi = tk.Frame(form, bg="white")
frame_kondisi.grid(row=9, column=0, columnspan=2, sticky="w")

for teks in ["Baru", "Bagus", "Cukup", "Rusak"]:
    tk.Radiobutton(frame_kondisi,
                   text=teks,
                   value=teks,
                   variable=kondisi_var,
                   bg="white").pack(side="left", padx=15)

# Checkbox
tersedia_var = tk.IntVar()
tk.Checkbutton(form,
               text="Buku Tersedia untuk Dipinjam",
               variable=tersedia_var,
               bg="white").grid(row=10, column=0, columnspan=2,
                                sticky="w", pady=10)

form.columnconfigure(0, weight=1)
form.columnconfigure(1, weight=1)

# ================= FUNGSI =================
def clear_form():
    global selected_index
    selected_index = None
    entry_judul.delete(0, tk.END)
    entry_penulis.delete(0, tk.END)
    entry_penerbit.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    combo_kategori.set("-- Pilih Kategori --")
    kondisi_var.set("")
    tersedia_var.set(0)

def tambah_data():
    clear_form()

def simpan_data():
    global selected_index

    judul = entry_judul.get()
    penulis = entry_penulis.get()
    penerbit = entry_penerbit.get()
    tahun = entry_tahun.get()
    kategori = combo_kategori.get()
    kondisi = kondisi_var.get()
    status = "Tersedia" if tersedia_var.get() == 1 else "Dipinjam"

    if judul == "" or penulis == "" or kategori == "-- Pilih Kategori --" or kondisi == "":
        messagebox.showwarning("Peringatan", "Data wajib belum lengkap!")
        return

    data = (judul, penulis, penerbit, tahun, kategori, kondisi, status)

    if selected_index is None:
        data_buku.append(data)
    else:
        data_buku[selected_index] = data

    tampilkan_data()
    clear_form()

def pilih_data(event):
    global selected_index
    selected = tree.focus()
    if selected:
        values = tree.item(selected, "values")
        selected_index = tree.index(selected)

        entry_judul.delete(0, tk.END)
        entry_judul.insert(0, values[0])

        entry_penulis.delete(0, tk.END)
        entry_penulis.insert(0, values[1])

        entry_penerbit.delete(0, tk.END)
        entry_penerbit.insert(0, values[2])

        entry_tahun.delete(0, tk.END)
        entry_tahun.insert(0, values[3])

        combo_kategori.set(values[4])
        kondisi_var.set(values[5])
        tersedia_var.set(1 if values[6] == "Tersedia" else 0)

def hapus_data():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
        return

    konfirmasi = messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data?")
    if konfirmasi:
        index = tree.index(selected)
        del data_buku[index]
        tampilkan_data()
        clear_form()

def keluar_app():
    root.quit()

# ================= TOMBOL =================
button_frame = tk.Frame(form_card, bg="white")
button_frame.pack(fill="x", padx=25, pady=(0, 20))

tk.Button(button_frame, text="➕ Tambah",
          bg="#17a2b8", fg="white",
          font=("Segoe UI", 10, "bold"),
          command=tambah_data).pack(side="left", padx=5)

tk.Button(button_frame, text="✏ Update",
          bg="#ffc107", fg="black",
          font=("Segoe UI", 10, "bold"),
          command=lambda: None).pack(side="left", padx=5)

tk.Button(button_frame, text="💾 Simpan",
          bg="#28a745", fg="white",
          font=("Segoe UI", 10, "bold"),
          command=simpan_data).pack(side="left", padx=5)

tk.Button(button_frame, text="🗑 Hapus",
          bg="#dc3545", fg="white",
          font=("Segoe UI", 10, "bold"),
          command=hapus_data).pack(side="left", padx=5)

tk.Button(button_frame, text="🚪 Keluar",
          bg="#6c757d", fg="white",
          font=("Segoe UI", 10, "bold"),
          command=keluar_app).pack(side="right", padx=5)

# ================= TABEL KANAN =================
table_card = tk.Frame(container, bg="white")
table_card.pack(side="right", fill="both", expand=True)

header_table = tk.Frame(table_card, bg="#6f42c1", height=60)
header_table.pack(fill="x")

tk.Label(header_table, text="☰ Daftar Buku",
         bg="#6f42c1", fg="white",
         font=("Segoe UI", 12, "bold")).pack(side="left", padx=15, pady=15)

badge = tk.Label(header_table, text="0 buku",
                 bg="#8e44ad", fg="white",
                 font=("Segoe UI", 9, "bold"),
                 padx=10, pady=3)
badge.pack(side="right", padx=15)

search_frame = tk.Frame(table_card, bg="white")
search_frame.pack(fill="x", padx=20, pady=(15, 0))

search_var = tk.StringVar()
tk.Label(search_frame, text="🔎",
         bg="white", font=("Segoe UI", 12)).pack(side="left")

entry_search = tk.Entry(search_frame, textvariable=search_var,
                        relief="solid", bd=1,
                        font=("Segoe UI", 10))
entry_search.pack(side="left", fill="x", expand=True, padx=10)

columns = ("Judul", "Penulis", "Penerbit", "Tahun", "Kategori", "Kondisi", "Status")
tree = ttk.Treeview(table_card, columns=columns, show="headings")
tree.pack(fill="both", expand=True, padx=20, pady=20)

for col in columns:
    tree.heading(col, text=col.upper())
    tree.column(col, width=120, anchor="w")

def update_badge():
    badge.config(text=f"{len(tree.get_children())} buku")

def tampilkan_data(filter_text=""):
    tree.delete(*tree.get_children())
    for item in data_buku:
        if filter_text.lower() in " ".join(item).lower():
            tree.insert("", tk.END, values=item)
    update_badge()

def live_search(*args):
    tampilkan_data(search_var.get())

search_var.trace("w", live_search)
tree.bind("<<TreeviewSelect>>", pilih_data)

root.mainloop()