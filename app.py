from flask import Flask, jsonify, render_template_string, request, redirect, url_for

app = Flask(__name__)

# Lista para almacenar los dispositivos
dispositivos_registrados = []

def sumar_numeros(a,b,c):
    return (a + b) / c

@app.route('/formulario')
def formulario():
    print("Mensaje XD")
    dispositivos_registrados.append("Leando Calderon")
    #render_template_string("""<h6></h6>""")
    #return str(dispositivos_registrados)
    #html = "<h6>"+dispositivos_registrados[0]+"</h6>"
    #return html
    n1 = 10 
    n2= 100
    n3 = 100
    html = "<h6>"+str((n1+n2)/100)+"</h6>"
    html += "</br>"
    html += "<div style= 'background-color:green; font-size:30px'>"+dispositivos_registrados[0]+"</div"
    return html 
if __name__ == '__main__':
    app.run(debug=True)