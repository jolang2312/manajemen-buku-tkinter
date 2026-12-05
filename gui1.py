import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Manajemen Data Buku")
root.geometry("1200x650")
root.configure(bg="#2c3e50")

selected_item = None

# ================= HEADER =================
header = tk.Frame(root, bg="#34495e", height=70)
header.pack(fill="x")

title = tk.Label(header, text="Manajemen Data Buku",
                 font=("Arial", 18, "bold"),
                 bg="#34495e", fg="white")
title.pack(anchor="w", padx=20, pady=(10,0))

subtitle = tk.Label(header,
                    text="Sistem Informasi Perpustakaan Digital",
                    font=("Arial", 10),
                    bg="#34495e", fg="lightgray")
subtitle.pack(anchor="w", padx=22)

# ================= MAIN FRAME =================
main = tk.Frame(root, bg="#2c3e50")
main.pack(fill="both", expand=True, padx=15, pady=15)

# ================= FRAME KIRI =================
frame_left = tk.Frame(main, bg="white", bd=0, relief="ridge")
frame_left.pack(side="left", fill="both", expand=True, padx=10)

label_form = tk.Label(frame_left,
                      text="Form Input Data Buku",
                      font=("Arial", 13, "bold"),
                      bg="#3b5bdb", fg="white", pady=10)
label_form.pack(fill="x")

form = tk.Frame(frame_left, bg="white", padx=20, pady=15)
form.pack(fill="both", expand=True)

def label_input(text):
    return tk.Label(form, text=text, bg="white", anchor="w")

label_input("Judul Buku *").pack(fill="x")
entry_judul = tk.Entry(form)
entry_judul.pack(fill="x", pady=5)

label_input("Penulis *").pack(fill="x")
entry_penulis = tk.Entry(form)
entry_penulis.pack(fill="x", pady=5)

label_input("Penerbit").pack(fill="x")
entry_penerbit = tk.Entry(form)
entry_penerbit.pack(fill="x", pady=5)

label_input("Tahun Terbit").pack(fill="x")
entry_tahun = tk.Entry(form)
entry_tahun.insert(0, "2024")
entry_tahun.pack(fill="x", pady=5)

label_input("Kategori").pack(fill="x")
combo_kategori = ttk.Combobox(form,
                              values=["Fiksi", "Non-Fiksi", "Teknologi", "Sejarah"],
                              state="readonly")
combo_kategori.pack(fill="x", pady=5)

label_input("Kondisi Buku").pack(fill="x")
kondisi = tk.StringVar(value="Baru")
for k in ["Baru", "Bagus", "Cukup", "Rusak"]:
    tk.Radiobutton(form, text=k,
                   variable=kondisi,
                   value=k,
                   bg="white").pack(anchor="w")

status_var = tk.BooleanVar()
tk.Checkbutton(form,
               text="Buku Tersedia untuk Dipinjam",
               variable=status_var,
               bg="white").pack(anchor="w", pady=5)

# ================= FRAME KANAN =================
frame_right = tk.Frame(main, bg="white")
frame_right.pack(side="right", fill="both", expand=True, padx=10)

label_table = tk.Label(frame_right,
                       text="Daftar Buku",
                       font=("Arial", 13, "bold"),
                       bg="#6f42c1", fg="white", pady=10)
label_table.pack(fill="x")

top_right = tk.Frame(frame_right, bg="white", pady=10)
top_right.pack(fill="x")

search_entry = tk.Entry(top_right)
search_entry.pack(side="left", fill="x", expand=True, padx=10)

jumlah_label = tk.Label(top_right, text="0 Buku",
                        bg="#6f42c1", fg="white",
                        padx=10)
jumlah_label.pack(side="right", padx=10)

columns = ("judul", "penulis", "kategori", "status")
tree = ttk.Treeview(frame_right, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col.capitalize())

tree.pack(fill="both", expand=True, padx=10, pady=10)

# ================= FUNGSI =================
def clear_form():
    entry_judul.delete(0, tk.END)
    entry_penulis.delete(0, tk.END)
    entry_penerbit.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_tahun.insert(0, "2024")
    combo_kategori.set("")
    kondisi.set("Baru")
    status_var.set(False)

def update_counter():
    jumlah_label.config(text=f"{len(tree.get_children())} Buku")

def simpan():
    global selected_item

    judul = entry_judul.get()
    penulis = entry_penulis.get()
    kategori = combo_kategori.get()
    status = "Tersedia" if status_var.get() else "Dipinjam"

    if judul == "" or penulis == "":
        messagebox.showwarning("Validasi", "Judul dan Penulis wajib diisi!")
        return

    if selected_item:
        tree.item(selected_item,
                  values=(judul, penulis, kategori, status))
        selected_item = None
    else:
        tree.insert("", tk.END,
                    values=(judul, penulis, kategori, status))

    clear_form()
    update_counter()

def pilih_data(event):
    global selected_item
    selected = tree.focus()
    if selected:
        selected_item = selected
        values = tree.item(selected, "values")

        entry_judul.delete(0, tk.END)
        entry_judul.insert(0, values[0])

        entry_penulis.delete(0, tk.END)
        entry_penulis.insert(0, values[1])

        combo_kategori.set(values[2])
        status_var.set(values[3] == "Tersedia")

def hapus():
    selected = tree.focus()
    if selected:
        tree.delete(selected)
        clear_form()
        update_counter()

def keluar():
    root.destroy()

tree.bind("<ButtonRelease-1>", pilih_data)

# ================= TOMBOL =================
button_frame = tk.Frame(form, bg="white")
button_frame.pack(pady=20)

tk.Button(button_frame, text="Tambah",
          bg="#4dabf7", fg="white",
          width=10, command=clear_form).pack(side="left", padx=5)

tk.Button(button_frame, text="Simpan",
          bg="#40c057", fg="white",
          width=10, command=simpan).pack(side="left", padx=5)

tk.Button(button_frame, text="Hapus",
          bg="#fa5252", fg="white",)

tk.Button(button_frame, text="Keluar",
          bg="#868e96", fg="white",
          width=10, command=keluar).pack(side="left", padx=5)

root.mainloop()
