from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Global data
members = []
expenses = {}

@app.route('/')
def home():
    return render_template('index.html', members=members, expenses=expenses)

@app.route('/add_member', methods=['POST'])
def add_member():
    name = request.form['name']
    if name and name not in members:
        members.append(name)
    return redirect(url_for('home'))

@app.route('/remove_member', methods=['POST'])
def remove_member():
    name = request.form['name']
    if name in members:
        members.remove(name)
        expenses.pop(name, None)
    return redirect(url_for('home'))

@app.route('/add_expense', methods=['POST'])
def add_expense():
    name = request.form['name']
    amount = int(request.form['amount'])
    if name in members:
        expenses[name] = expenses.get(name, 0) + amount
    return redirect(url_for('home'))

@app.route('/outstanding')
def outstanding():
    total_members = len(members)
    total_expense = sum(expenses.values())
    avg = total_expense // total_members if total_members > 0 else 0
    balance_sheet = {}

    for m in members:
        paid = expenses.get(m, 0)
        balance = paid - avg
        balance_sheet[m] = balance

    return render_template('outstanding.html', balance_sheet=balance_sheet, avg=avg, total=total_expense)

if __name__ == '__main__':
    app.run(debug=True)
