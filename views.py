from django.http import HttpResponse,JsonResponse
def saludar (request):
    return HttpResponse("<h1>hola mundo este es mi primera vista de django!</h1>")

def bienvenida (request):
    return HttpResponse('Bienvenido a mi página web')

def sumar(request):
    a = int(request.GET.get("a"))
    b = int(request.Get.get("b"))

    resultado = a + b

    return JsonResponse( {
        "resultado" : resultado

    })

# solicitar nombre y apellido
# solicitar año de nacimiento y calcular edad

#metodo get

from datetime import datetime

def calcular_edad(request):
    anio_nacimmiento = int(request.Get.get("anio_nacimiento"))
    edad = int(datetime.now().year) - anio_nacimmiento

    return JsonResponse({"edad":edad})

# metodo post(simular el envio de datos desde el front)



import json

def insertar_producto(request):
    if request.method == "POST":
        data = json.loads(request.body)
        nombre = data.get("nombre")
        precio = data.get("precio")

        respuesta= {
            "nombre" : nombre,
            "precio" : precio

        }

        return JsonResponse(respuesta)

    return JsonResponse({"error":"Metodo_incorrecto"})

# ver conexion django mysql

from django.db import connection 

def listar_personas (request):
    with connection.cursor() as cursor:
      cursor.execute ("SELECT * FROM personas")  
      personas = cursor.fetchall()

      return JsonResponse ({"personas":personas})
    




# ejemplo de json, va entre corchetes
# {
 #   "clave" : "valor"
 #   "nombbre" : "pepito"
# }


