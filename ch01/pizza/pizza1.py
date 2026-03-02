import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ================== 가격 설정 ==================
PIZZA_PRICES = {
    "페퍼로니": 3000,
    "치즈": 2500,
    "불고기": 3500
}

TOPPING_PRICES = {
    "치즈 추가": 500,
    "베이컨": 700,
    "올리브": 300
}

DELIVERY_FEE = 2000

orders = []

# ================== 기능 함수 ==================
def calculate_price(pizza, slices, order_type, toppings, student, coupon):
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
    total = sum(order["price"] for order in orders)
    total_label.config(text=f"총 결제 금액: {total:,}원")

def add_order():
    pizza = pizza_var.get()
    slices = int(slice_var.get())
    order_type = order_type_var.get()
    coupon = coupon_entry.get().strip()
    student = student_var.get()

    toppings = [t for t, v in topping_vars.items() if v.get()]

    price = calculate_price(pizza, slices, order_type, toppings, student, coupon)
    time = datetime.now().strftime("%H:%M:%S")

    text = f"[{time}] {pizza} {slices}조각 / {order_type}"
    if toppings:
        text += " / " + ",".join(toppings)
    text += f" → {price:,}원"

    orders.append({
        "text": text,
        "price": price
    })

    order_listbox.insert(tk.END, text)
    update_total()

def delete_order():
    selected = order_listbox.curselection()
    if not selected:
        return
    index = selected[0]
    order_listbox.delete(index)
    orders.pop(index)
    update_total()

def show_receipt():
    if not orders:
        messagebox.showwarning("알림", "주문 내역이 없습니다.")
        return

    win = tk.Toplevel(root)
    win.title("영수증")
    win.geometry("350x400")

    text = tk.Text(win)
    text.pack(expand=True, fill="both")

    text.insert(tk.END, "🍕 피자 주문 영수증 🍕\n\n")

    total = 0
    for i, o in enumerate(orders, 1):
        text.insert(tk.END, f"{i}. {o['text']}\n")
        total += o["price"]

    text.insert(tk.END, f"\n총 결제 금액: {total:,}원")
    text.config(state="disabled")

def save_to_file():
    if not orders:
        return

    filename = f"pizza_order_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        for o in orders:
            f.write(o["text"] + "\n")

    messagebox.showinfo("저장 완료", f"{filename} 파일로 저장되었습니다.")

# ================== UI ==================
root = tk.Tk()
root.title("🍕 Pizza Order System")
root.geometry("720x650")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("맑은 고딕", 10), padding=6)
style.configure("Title.TLabel", font=("맑은 고딕", 16, "bold"))

ttk.Label(root, text="🍕 조각 피자 주문 시스템", style="Title.TLabel").pack(pady=10)

# 피자 선택
pizza_var = tk.StringVar(value="페퍼로니")
ttk.Label(root, text="피자 종류").pack()
for p in PIZZA_PRICES:
    ttk.Radiobutton(root, text=p, variable=pizza_var, value=p).pack(anchor="w", padx=200)

# 조각 수
ttk.Label(root, text="조각 수").pack()
slice_var = tk.StringVar(value="1")
ttk.Spinbox(root, from_=1, to=20, textvariable=slice_var, width=5).pack()

# 포장/배달
order_type_var = tk.StringVar(value="포장")
ttk.Label(root, text="주문 방식").pack(pady=5)
ttk.Radiobutton(root, text="포장", variable=order_type_var, value="포장").pack()
ttk.Radiobutton(root, text="배달 (+2,000원)", variable=order_type_var, value="배달").pack()

# 토핑
ttk.Label(root, text="토핑 추가").pack(pady=5)
topping_vars = {}
for t in TOPPING_PRICES:
    v = tk.BooleanVar()
    topping_vars[t] = v
    ttk.Checkbutton(root, text=f"{t} (+{TOPPING_PRICES[t]}원)", variable=v).pack(anchor="w", padx=200)

# 할인
student_var = tk.BooleanVar()
ttk.Checkbutton(root, text="학생 할인 (10%)", variable=student_var).pack(pady=5)

ttk.Label(root, text="할인 쿠폰").pack()
coupon_entry = ttk.Entry(root, width=15)
coupon_entry.pack()
ttk.Label(root, text="(SALE10 / SALE20)").pack()

# 버튼
ttk.Button(root, text="주문 추가", command=add_order).pack(pady=10)

# 주문 내역
ttk.Label(root, text="🧾 주문 내역").pack()
order_listbox = tk.Listbox(root, width=90, height=8)
order_listbox.pack()

btn_frame = ttk.Frame(root)
btn_frame.pack(pady=5)
ttk.Button(btn_frame, text="선택 주문 삭제", command=delete_order).grid(row=0, column=0, padx=5)
ttk.Button(btn_frame, text="영수증 보기", command=show_receipt).grid(row=0, column=1, padx=5)
ttk.Button(btn_frame, text="파일 저장", command=save_to_file).grid(row=0, column=2, padx=5)

# 총액
total_label = ttk.Label(root, text="총 결제 금액: 0원", font=("맑은 고딕", 12, "bold"))
total_label.pack(pady=10)

root.mainloop()

#여기 있는거 누구신지
