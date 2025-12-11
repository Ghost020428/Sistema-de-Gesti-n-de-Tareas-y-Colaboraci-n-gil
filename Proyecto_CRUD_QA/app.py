from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'clave_secreta_itla'

# Base de datos simulada en memoria
users = {"estudiante@itla.edu.do": "Itla.2025_Seguro!"}

# Lista de tareas (Diccionario para simular DB)
# Estructura: {'id': 1, 'titulo': '...', 'estado': 'Pendiente'}
tasks = []
task_id_counter = 1

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        if email in users and users[email] == password:
            session['user'] = email
            return redirect(url_for('dashboard'))
        else:
            error = "Usuario o contraseña incorrectos"
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    # --- LÓGICA DEL SPRINT 3: FILTROS Y BÚSQUEDA ---
    
    # 1. Obtener parámetros de la URL (ej: /dashboard?q=leche&estado=Pendiente)
    query = request.args.get('q', '').lower() # Texto a buscar
    status_filter = request.args.get('estado', '') # Filtro de estado
    
    filtered_tasks = []
    
    for task in tasks:
        # Condición 1: ¿Coincide el nombre? (Búsqueda)
        match_query = query in task['title'].lower() if query else True
        
        # Condición 2: ¿Coincide el estado? (Filtro)
        match_status = (task['status'] == status_filter) if status_filter else True
        
        # Si cumple AMBAS, se agrega a la lista final
        if match_query and match_status:
            filtered_tasks.append(task)

    return render_template('dashboard.html', tasks=filtered_tasks, user=session['user'])

# --- RUTAS NUEVAS DEL SPRINT 2 ---

@app.route('/add_task', methods=['POST'])
def add_task():
    global task_id_counter
    title = request.form['title']
    if title:
        new_task = {
            'id': task_id_counter,
            'title': title,
            'status': 'Pendiente'
        }
        tasks.append(new_task)
        task_id_counter += 1
    return redirect(url_for('dashboard'))

@app.route('/delete/<int:id>')
def delete_task(id):
    global tasks
    # Filtramos la lista para dejar fuera la tarea con ese ID
    tasks = [t for t in tasks if t['id'] != id]
    return redirect(url_for('dashboard'))

@app.route('/complete/<int:id>')
def complete_task(id):
    for task in tasks:
        if task['id'] == id:
            task['status'] = 'Completada'
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)