import tkinter as tk
from tkinter import ttk
from datetime import datetime

# ================== 데이터 ==================
PIZZA_PRICES = {"페퍼로니": 3000, "치즈": 2500, "불고기": 3500}
TOPPING_PRICES = {"치즈 추가": 500, "베이컨": 700, "올리브": 300}
DELIVERY_FEE = 2000
orders = []

# ================== 계산 ==================
def calc_price(pizza, slices, order_type, toppings, student, coupon):
    total = PIZZA_PRICES[pizza] * slices
    for t in toppings:
        total += TOPPING_PRICES[t]
    if order_type == "배달":
        total += DELIVERY_FEE
    if student:
        total *= 0.9
    if coupon == "SALE10":
        total *= 0.9
    elif coupon == "SALE20":
        total *= 0.8
    return int(total)

def update_total():
    total = sum(o["price"] for o in orders)
    total_label.config(text=f"TOTAL  {total:,}원")

# ================== 이벤트 ==================
def add_order():
    toppings = [t for t, v in topping_vars.items() if v.get()]
    price = calc_price(
        pizza_var.get(),
        int(slice_var.get()),
        order_type_var.get(),
        toppings,
        student_var.get(),
        coupon_entry.get().strip()
    )

    time = datetime.now().strftime("%H:%M:%S")
    text = f"[{time}] {pizza_var.get()} {slice_var.get()}조각 / {order_type_var.get()}"
    if toppings:
        text += " / " + ", ".join(toppings)
    text += f" → {price:,}원"

    orders.append({"text": text, "price": price})
    order_listbox.insert(tk.END, text)
    update_total()

def delete_order():
    if not order_listbox.curselection():
        return
    i = order_listbox.curselection()[0]
    order_listbox.delete(i)
    orders.pop(i)
    update_total()

# ================== UI ==================
root = tk.Tk()
root.title("Pizza Order POS")
root.geometry("760x720")
root.configure(bg="#1F1F1F")

style = ttk.Style()
style.theme_use("clam")

# ---------- 스타일 ----------
style.configure("Title.TLabel",
    background="#1F1F1F", foreground="#F5A623",
    font=("맑은 고딕", 20, "bold")
)

style.configure("Card.TFrame",
    background="#2E2E2E"
)

style.configure("Label.TLabel",
    background="#2E2E2E", foreground="#EAEAEA",
    font=("맑은 고딕", 10)
)

# 버튼 스타일
style.configure("Primary.TButton",
    background="#F5A623", foreground="#1F1F1F",
    font=("맑은 고딕", 11, "bold"),
    padding=(14, 8),
    borderwidth=0
)
style.map("Primary.TButton",
    background=[("active", "#FFB84D")]
)

style.configure("Sub.TButton",
    background="#3C3F41", foreground="white",
    font=("맑은 고딕", 10),
    padding=(12, 6),
    borderwidth=0
)
style.map("Sub.TButton",
    background=[("active", "#4B4B4B")]
)

# 체크박스
style.configure("Custom.TCheckbutton",
    background="#2E2E2E",
    foreground="#EAEAEA",
    font=("맑은 고딕", 10),
    indicatorcolor="#F5A623"
)
style.map("Custom.TCheckbutton",
    indicatorcolor=[("selected", "#F5A623")],
    foreground=[("active", "white")]
)

# ================== 레이아웃 ==================
ttk.Label(root, text="🍕 Pizza Order System", style="Title.TLabel").pack(pady=15)

card = ttk.Frame(root, style="Card.TFrame", padding=20)
card.pack(padx=20, fill="x")

# 피자
pizza_var = tk.StringVar(value="페퍼로니")
ttk.Label(card, text="피자 종류", style="Label.TLabel").pack(anchor="w")
for p in PIZZA_PRICES:
    ttk.Radiobutton(card, text=p, variable=pizza_var, value=p).pack(anchor="w")

# 조각
ttk.Label(card, text="조각 수", style="Label.TLabel").pack(anchor="w", pady=(8, 0))
slice_var = tk.StringVar(value="1")
ttk.Spinbox(card, from_=1, to=20, textvariable=slice_var, width=6).pack(anchor="w")

# 포장/배달
order_type_var = tk.StringVar(value="포장")
ttk.Label(card, text="주문 방식", style="Label.TLabel").pack(anchor="w", pady=(8, 0))
ttk.Radiobutton(card, text="포장", variable=order_type_var, value="포장").pack(anchor="w")
ttk.Radiobutton(card, text="배달 (+2,000)", variable=order_type_var, value="배달").pack(anchor="w")

# 토핑
ttk.Label(card, text="토핑 추가", style="Label.TLabel").pack(anchor="w", pady=(8, 0))
topping_vars = {}
for t in TOPPING_PRICES:
    v = tk.BooleanVar()
    topping_vars[t] = v
    ttk.Checkbutton(
        card,
        text=f"{t} (+{TOPPING_PRICES[t]})",
        variable=v,
        style="Custom.TCheckbutton"
    ).pack(anchor="w")

# 할인
student_var = tk.BooleanVar()
ttk.Checkbutton(
    card,
    text="학생 할인 10%",
    variable=student_var,
    style="Custom.TCheckbutton"
).pack(anchor="w", pady=(6, 0))

coupon_entry = ttk.Entry(card, width=18)
coupon_entry.pack(anchor="w", pady=4)
ttk.Label(card, text="쿠폰: SALE10 / SALE20", style="Label.TLabel").pack(anchor="w")

# 버튼
ttk.Button(root, text="주문 추가", style="Primary.TButton", command=add_order).pack(pady=18)

# 주문 리스트
order_listbox = tk.Listbox(
    root,
    bg="#141414", fg="#EAEAEA",
    selectbackground="#F5A623",
    relief="flat",
    height=8
)
order_listbox.pack(padx=20, fill="x")

btn_frame = ttk.Frame(root, style="Card.TFrame")
btn_frame.pack(pady=10)
ttk.Button(btn_frame, text="삭제", style="Sub.TButton", command=delete_order).grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="영수증", style="Sub.TButton").grid(row=0, column=1, padx=5)

total_label = ttk.Label(
    root,
    text="TOTAL  0원",
    foreground="#F5A623",
    background="#1F1F1F",
    font=("맑은 고딕", 14, "bold")
)
total_label.pack(pady=10)

root.mainloop()
