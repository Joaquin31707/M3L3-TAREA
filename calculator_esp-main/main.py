# Importar
from flask import Flask, render_template, request

app = Flask(__name__)

def result_calculate(size, lights, device):
    # Variables que permiten calcular el consumo energético de los aparatos
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5   
    return size * home_coef + lights * light_coef + device * devices_coef 

# La primera página
@app.route('/')
def index():
    return render_template('index.html')

# Segunda página
@app.route('/<size>')
def lights(size):
    return render_template(
        'lights.html', 
        size=size
    )

# La tercera página
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
        'electronics.html',                           
        size=size, 
        lights=lights                           
    )

# Cálculo final
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    return render_template(
        'end.html', 
        result=result_calculate(
            int(size),
            int(lights), 
            int(device)
        )
    )

# El formulario
@app.route('/form')
def form():
    return render_template('form.html')

# Resultados del formulario + guardado en TXT
@app.route('/submit', methods=['POST'])
def submit_form():
    # Declarar variables para la recogida de datos
    name = request.form['name']
    email = request.form['email']
    address = request.form['address']
    date = request.form['date']
    time = request.form['time']

    # ✅ Guardar datos en form.txt
    with open('form.txt', 'a') as f:
        f.write(name + '\n')
        f.write(email + '\n')
        f.write(address + '\n')
        f.write(date + '\n')
        f.write(time + '\n')
        f.write('---\n')  # separador entre registros

    # Mostrar resultados en la página
    return render_template(
        'form_result.html', 
        name=name,
        email=email,
        address=address,
        date=date,
        time=time
    )

# Ejecutar app
if __name__ == '__main__':
    app.run(debug=True)