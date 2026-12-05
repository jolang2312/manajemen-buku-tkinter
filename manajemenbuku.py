import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("📚 Manajemen Buku Modern")
root.geometry("1100x550")
root.configure(bg="#2c3e50")

data_buku = []
selected_index = None

# ================= STYLE =================
style = ttk.Style()
style.theme_use("clam")

style.configure("Treeview",
                background="#ecf0f1",
                foreground="black",
                rowheight=25,
                fieldbackground="#ecf0f1")

style.map("Treeview",
          background=[('selected', '#3498db')])

# ================= FRAME FORM =================
frame_form = tk.LabelFrame(root, text=" Form Data Buku ",
                           bg="#34495e", fg="white",
                           padx=15, pady=15)
frame_form.pack(side="left", fill="both", padx=15, pady=15)

label_style = {"bg": "#34495e", "fg": "white", "font": ("Segoe UI", 10)}
entry_style = {"width": 25}

# ---- ROW 1
tk.Label(frame_form, text="Judul Buku", **label_style).grid(row=0, column=0, sticky="w", pady=3)
entry_judul = tk.Entry(frame_form, **entry_style)
entry_judul.grid(row=1, column=0, padx=5)

tk.Label(frame_form, text="Penulis", **label_style).grid(row=0, column=1, sticky="w", pady=3)
entry_penulis = tk.Entry(frame_form, **entry_style)
entry_penulis.grid(row=1, column=1, padx=5)

# ---- ROW 2
tk.Label(frame_form, text="Penerbit", **label_style).grid(row=2, column=0, sticky="w", pady=3)
entry_penerbit = tk.Entry(frame_form, **entry_style)
entry_penerbit.grid(row=3, column=0, padx=5)

tk.Label(frame_form, text="Tahun Terbit", **label_style).grid(row=2, column=1, sticky="w", pady=3)
entry_tahun = tk.Entry(frame_form, **entry_style)
entry_tahun.grid(row=3, column=1, padx=5)

# ---- Kondisi Buku
tk.Label(frame_form, text="Kondisi Buku", **label_style).grid(row=4, column=0, sticky="w", pady=5)

kondisi_var = tk.StringVar()
ttk.Combobox(frame_form,
             textvariable=kondisi_var,
             values=["Baru", "Bekas", "Rusak Ringan"],
             state="readonly").grid(row=5, column=0, padx=5, pady=5)

# ================= FUNGSI =================
def clear_form():
    global selected_index
    selected_index = None
    entry_judul.delete(0, tk.END)
    entry_penulis.delete(0, tk.END)
    entry_penerbit.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    kondisi_var.set("")

def tambah_data():
    clear_form()

def simpan_data():
    global selected_index

    data = (
        entry_judul.get(),
        entry_penulis.get(),
        entry_penerbit.get(),
        entry_tahun.get(),
        kondisi_var.get()
    )

    if "" in data:
        messagebox.showwarning("Peringatan", "Data belum lengkap!")
        return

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

        kondisi_var.set(values[4])

def hapus_data():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data dulu!")
        return

    index = tree.index(selected)
    del data_buku[index]
    tampilkan_data()
    clear_form()

def keluar():
    root.destroy()

def tampilkan_data(filter_text=""):
    tree.delete(*tree.get_children())
    for item in data_buku:
        if filter_text.lower() in " ".join(item).lower():
            tree.insert("", tk.END, values=item)

def cari_data(*args):
    tampilkan_data(search_var.get())

# ================= TOMBOL ICON =================
btn_style = {"width": 18, "font": ("Segoe UI", 10, "bold")}

tk.Button(frame_form, text="➕ Tambah", bg="#1abc9c",
          command=tambah_data, **btn_style).grid(row=6, column=0, pady=5)

tk.Button(frame_form, text="💾 Simpan", bg="#3498db",
          command=simpan_data, **btn_style).grid(row=6, column=1, pady=5)

tk.Button(frame_form, text="🗑 Hapus", bg="#e74c3c",
          command=hapus_data, **btn_style).grid(row=7, column=0, pady=5)

tk.Button(frame_form, text="🚪 Keluar", bg="#95a5a6",
          command=keluar, **btn_style).grid(row=7, column=1, pady=5)

# ================= FRAME TABEL =================
frame_table = tk.Frame(root, bg="#ecf0f1")
frame_table.pack(side="right", fill="both", expand=True, padx=15, pady=15)

# Search dengan icon
search_var = tk.StringVar()
search_var.trace("w", cari_data)

tk.Label(frame_table, text="🔍 Cari Buku:",
         font=("Segoe UI", 11, "bold"),
         bg="#ecf0f1").pack(anchor="w")

tk.Entry(frame_table, textvariable=search_var,
         font=("Segoe UI", 10)).pack(fill="x", pady=5)

# Treeview
columns = ("Judul", "Penulis", "Penerbit", "Tahun", "Kondisi")
tree = ttk.Treeview(frame_table, columns=columns, show="headings")
tree.pack(fill="both", expand=True)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.bind("<<TreeviewSelect>>", pilih_data)

root.mainloop()