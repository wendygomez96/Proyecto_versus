from flask import Flask, render_template, jsonify
import psutil
import platform
import os

app = Flask(__name__)

# Catálogo con especificaciones técnicas reales de referencia
CATALOGO_PROCESADORES = {
    "i7-14700K": {
        "nombre": "Intel Core i7-14700K",
        "marca": "Intel",
        "segmento": "Escritorio (14.ª gen)",
        "nucleos": 20,
        "hilos": 28,
        "frecuencia_base_ghz": 3.4,
        "frecuencia_turbo_ghz": 5.6,
        "cache_l3_mb": 33,
        "tdp_w": 125,
        "socket": "LGA 1700"
    },
    "i5-14600K": {
        "nombre": "Intel Core i5-14600K",
        "marca": "Intel",
        "segmento": "Escritorio (14.ª gen)",
        "nucleos": 14,
        "hilos": 20,
        "frecuencia_base_ghz": 3.5,
        "frecuencia_turbo_ghz": 5.3,
        "cache_l3_mb": 24,
        "tdp_w": 125,
        "socket": "LGA 1700"
    },
    "ryzen-7-7800X3D": {
        "nombre": "AMD Ryzen 7 7800X3D",
        "marca": "AMD",
        "segmento": "Escritorio (Zen 4 / 3D V-Cache)",
        "nucleos": 8,
        "hilos": 16,
        "frecuencia_base_ghz": 4.2,
        "frecuencia_turbo_ghz": 5.0,
        "cache_l3_mb": 96,
        "tdp_w": 120,
        "socket": "AM5"
    },
    "ryzen-9-7900X": {
        "nombre": "AMD Ryzen 9 7900X",
        "marca": "AMD",
        "segmento": "Escritorio (Zen 4)",
        "nucleos": 12,
        "hilos": 24,
        "frecuencia_base_ghz": 4.7,
        "frecuencia_turbo_ghz": 5.6,
        "cache_l3_mb": 64,
        "tdp_w": 170,
        "socket": "AM5"
    },
    "ryzen-7-8845HS": {
        "nombre": "AMD Ryzen 7 8845HS",
        "marca": "AMD",
        "segmento": "Portátil (Hawk Point)",
        "nucleos": 8,
        "hilos": 16,
        "frecuencia_base_ghz": 3.8,
        "frecuencia_turbo_ghz": 5.1,
        "cache_l3_mb": 16,
        "tdp_w": 45,
        "socket": "FP8 (soldado)"
    },
    "core-ultra-7-155H": {
        "nombre": "Intel Core Ultra 7 155H",
        "marca": "Intel",
        "segmento": "Portátil (Meteor Lake)",
        "nucleos": 16,
        "hilos": 22,
        "frecuencia_base_ghz": 1.4,
        "frecuencia_turbo_ghz": 4.8,
        "cache_l3_mb": 24,
        "tdp_w": 28,
        "socket": "BGA (soldado)"
    }
}

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/api/procesadores')
def obtener_procesadores():
    return jsonify(CATALOGO_PROCESADORES)

@app.route('/api/sistema')
def obtener_rendimiento():
    cpu_uso = psutil.cpu_percent(interval=0.4)
    nucleos_cpu = psutil.cpu_count(logical=True)

    ram = psutil.virtual_memory()
    ram_uso = ram.percent
    ram_total = round(ram.total / (1024 ** 3), 2)
    ram_usada = round(ram.used / (1024 ** 3), 2)

    disco = psutil.disk_usage('/')
    disco_uso = disco.percent
    disco_total = round(disco.total / (1024 ** 3), 2)

    sistema = f"{platform.system()} {platform.release()}"
    procesador = platform.processor() or "Procesador estándar"

    return jsonify({
        'cpu': cpu_uso,
        'nucleos': nucleos_cpu,
        'ram_porcentaje': ram_uso,
        'ram_usada': ram_usada,
        'ram_total': ram_total,
        'disco_porcentaje': disco_uso,
        'disco_total': disco_total,
        'sistema': sistema,
        'procesador': procesador
    })

if __name__ == '__main__':
    puerto = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=puerto)