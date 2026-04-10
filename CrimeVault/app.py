from flask import Flask, render_template, request, redirect, url_for
from blockchain import blockchain
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

app = Flask(__name__)
crimevault = blockchain()

USERNAME = 'admin'
PASSWORD = 'password'

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == USERNAME and password == PASSWORD:
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid username or password'
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    status = 'secure' if crimevault.verify_chain() else 'Tampered'
    return render_template('dashboard.html', status=status)

@app.route('/add_record', methods=['GET','POST'])
def add_record():
    if request.method == 'POST':
        record = {
            'aadhar': request.form['aadhar'],
            'name': request.form['name'],
            'age': request.form['age'],
            'gender': request.form['gender'],
            'crime_type': request.form['crime_type'],
            'case_number': request.form['case_number'],
            'police_station': request.form['police_station'],
        }
        crimevault.add_block(record)
        return redirect(url_for('view_records'))
    return render_template('add_record.html')

@app.route('/view_records')
def view_records():
    return render_template('view_records.html', records=crimevault.get_blocks())

@app.route('/search', methods=['GET', 'POST'])
def search():
    result = None
    if request.method == 'POST':
        aadhar = request.form['aadhar']
        result = crimevault.search_by_aadhar(aadhar)
    return render_template('search.html', result=result)

@app.route('/generate_report/<aadhar>')
def generate_report(aadhar):
    record = crimevault.search_by_aadhar(aadhar)
    if not record:
        return 'Record not found'
    
    if not os.path.exists('reports'):
        os.makedirs('reports')
    

    filename = f"reports/{aadhar}.pdf"
    pdf = canvas.Canvas(filename, pagesize=letter)

    pdf.setTitle('CrimeVault Report')
    pdf.setFont('Helvetica-Bold', 18)
    pdf.drawString(180, 750, 'CrimeVault Report')

    pdf.setFont('Helvetica', 12)
    pdf.drawString(100, 700, f"Aadhar: {record['aadhar']}")
    pdf.drawString(100, 675, f"Name: {record['name']}")
    pdf.drawString(100, 650, f"Age: {record['age']}")
    pdf.drawString(100, 625, f"Gender: {record['gender']}")
    pdf.drawString(100, 600, f"Crime Type: {record['crime_type']}")
    pdf.drawString(100, 575, f"Case Number: {record['case_number']}")
    pdf.drawString(100, 550, f"Police Station: {record['police_station']}")

    pdf.save()
    return f'Report generated successfully: {filename}'


if __name__ == '__main__':
    app.run(debug=True)
