
from flask import Flask, render_template, request, redirect, url_for
import database

app = Flask(__name__)

database.init_db()

@app.route('/')
def index():
    alumnos = database.get_all_alumnos()
    return render_template('index.html', alumnos=alumnos)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        database.add_alumno(nombre, apellido, edad)
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    alumno = database.get_alumno(id)
    if request.method == 'POST':
        nombre = request.form['nombre']
        apellido = request.form['apellido']
        edad = request.form['edad']
        database.update_alumno(id, nombre, apellido, edad)
        return redirect(url_for('index'))
    return render_template('edit.html', alumno=alumno)

@app.route('/delete/<int:id>')
def delete(id):
    database.delete_alumno(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
