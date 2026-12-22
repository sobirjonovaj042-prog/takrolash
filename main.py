from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Ombordagi noutbuklar
notebooks = [
    {"id": 1, "name": "Lenovo IdeaPad Slim 5", "price": 7800000, "memory": "16 GB RAM / 512 GB SSD"},
    {"id": 2, "name": "ASUS VivoBook 15", "price": 6900000, "memory": "8 GB RAM / 512 GB SSD"},
    {"id": 3, "name": "HP Pavilion Aero 13", "price": 9800000, "memory": "16 GB RAM / 1 TB SSD"},
    {"id": 4, "name": "Acer Aspire 5", "price": 6200000, "memory": "16 GB RAM / 512 GB SSD"},
    {"id": 5, "name": "Apple MacBook Air M2", "price": 12500000, "memory": "16 GB RAM / 256 GB SSD"},
]

# Sotilgan noutbuklar ro'yxati
sold = []
next_id = 6


@app.route("/")
def index():
    message = request.args.get("message", "")
    total_revenue = sum(item["price"] for item in sold)
    return render_template(
        "index.html",
        notebooks=notebooks,
        sold=sold,
        total_revenue=total_revenue,
        message=message,
    )


@app.route("/add", methods=["POST"])
def add_notebook():
    global next_id
    name = request.form.get("name", "").strip()
    price_raw = request.form.get("price", "").strip().replace(" ", "")
    memory = request.form.get("memory", "").strip()

    if not name or not price_raw or not memory:
        return redirect(url_for("index", message="Iltimos, barcha maydonlarni to'ldiring!"))

    try:
        price = int(price_raw)
    except ValueError:
        return redirect(url_for("index", message="Narxni faqat raqam bilan kiriting!"))

    notebooks.append({
        "id": next_id,
        "name": name,
        "price": price,
        "memory": memory,
    })
    next_id += 1
    return redirect(url_for("index", message=f"'{name}' omborga qo'shildi!"))


@app.route("/sell/<int:nb_id>", methods=["POST"])
def sell_notebook(nb_id):
    for i, nb in enumerate(notebooks):
        if nb["id"] == nb_id:
            sold_item = notebooks.pop(i)
            sold.append(sold_item)
            return redirect(url_for("index", message=f"'{sold_item['name']}' sotildi!"))
    return redirect(url_for("index", message="Noutbuk topilmadi."))


@app.route("/delete/<int:nb_id>", methods=["POST"])
def delete_notebook(nb_id):
    for i, nb in enumerate(notebooks):
        if nb["id"] == nb_id:
            removed = notebooks.pop(i)
            return redirect(url_for("index", message=f"'{removed['name']}' ro'yxatdan o'chirildi."))
    return redirect(url_for("index", message="Noutbuk topilmadi."))


if __name__ == "__main__":
    app.run(debug=True)