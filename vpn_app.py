import os
import subprocess
import tkinter as tk
from tkinter import messagebox
import ctypes, sys

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except Exception:
        return False

if not is_admin():
    # перезапускаем сами себя с запросом UAC-окошка
    ctypes.windll.shell32.ShellExecuteW(
        None, "runas", sys.executable, f'"{os.path.abspath(sys.argv[0])}"', None, 1)
    sys.exit()









WG      = r"C:\Program Files\WireGuard\wireguard.exe"
WG_SHOW = r"C:\Program Files\WireGuard\wg.exe"
CONF    = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pupkin.conf")

def connect():
    if not os.path.exists(CONF):
        messagebox.showerror("Ошибка", f"Не найден конфиг:\n{CONF}")
        return
    subprocess.Popen([WG, "/installtunnelservice", CONF],
                     creationflags=subprocess.CREATE_NO_WINDOW)

def disconnect():
    name = os.path.splitext(os.path.basename(CONF))[0]
    subprocess.Popen([WG, "/uninstalltunnelservice", name],
                     creationflags=subprocess.CREATE_NO_WINDOW)

def status():
    r = subprocess.run([WG_SHOW, "show"], capture_output=True, text=True)
    text.delete("1.0", tk.END)
    text.insert(tk.END, (r.stdout or r.stderr).strip())

root = tk.Tk()
root.title("Мой VPN")
root.geometry("420x300")

btn_on  = tk.Button(root, text="Включить VPN",  width=20, command=connect)
btn_off = tk.Button(root, text="Выключить VPN", width=20, command=disconnect)
btn_st  = tk.Button(root, text="Обновить статус", width=20, command=status)

btn_on.pack(pady=6)
btn_off.pack(pady=6)
btn_st.pack(pady=6)

text = tk.Text(root, height=10, width=50)
text.pack(padx=10, pady=10)

root.mainloop()
