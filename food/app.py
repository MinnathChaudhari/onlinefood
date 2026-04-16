from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

# Dummy database
users = {}
orders = []

# ✅ Image URLs added here
menu = [
    {
        "id": 1,
        "name": "Pizza",
        "price": 250,
        "img": "https://t3.ftcdn.net/jpg/00/27/57/96/360_F_27579652_tM7V4fZBBw8RLmZo0Bi8WhtO2EosTRFD.jpg"
    },
    {
        "id": 2,
        "name": "Burger",
        "price": 120,
        "img": "https://img.freepik.com/free-photo/classic-cheese-burger-with-beef-cutlet-vegetables-onions-isolated-white-background_123827-29709.jpg?semt=ais_hybrid&w=740&q=80"
    },
    {
        "id": 3,
        "name": "Pasta",
        "price": 180,
        "img": "https://img.freepik.com/free-photo/penne-pasta-tomato-sauce-with-chicken-tomatoes-wooden-table_2829-19744.jpg?semt=ais_hybrid&w=740&q=80"
    },
    {
        "id": 4,
        "name": "Cold Drink",
        "price": 60,
        "img": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT6aV0jj96YX8Y4DsAjWyPg4ZhESgX1as6TGg&s"
    }
]

# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        u = request.form['username']
        p = request.form['password']

        if u == "admin" and p == "admin":
            session['admin'] = True
            return redirect('/admin')

        if u in users and users[u] == p:
            session['user'] = u
            return redirect('/menu')

    return render_template('login.html')


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        users[request.form['username']] = request.form['password']
        return redirect('/')
    return render_template('register.html')


# ---------------- MENU ----------------
@app.route('/menu')
def menu_page():
    if 'user' not in session:
        return redirect('/')
    return render_template('menu.html', menu=menu)


# ---------------- ORDER ----------------
@app.route('/order/<int:id>', methods=['GET', 'POST'])
def order(id):
    item = next((i for i in menu if i['id'] == id), None)

    if request.method == 'POST':
        qty = int(request.form['quantity'])
        total = qty * item['price']

        session['order'] = {
            "item": item['name'],
            "quantity": qty,
            "total": total
        }
        return redirect('/payment')

    return render_template('order.html', item=item)


# ---------------- PAYMENT ----------------
@app.route('/payment', methods=['GET', 'POST'])
def payment():
    if request.method == 'POST':
        order = session.get('order')
        order['user'] = session['user']
        orders.append(order)
        return redirect('/success')

    return render_template('payment.html')


# ---------------- SUCCESS ----------------
@app.route('/success')
def success():
    return render_template('success.html')


# ---------------- ADMIN ----------------
@app.route('/admin')
def admin():
    if 'admin' not in session:
        return redirect('/')
    return render_template('admin.html', orders=orders)


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)