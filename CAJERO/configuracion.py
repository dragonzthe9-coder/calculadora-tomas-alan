_clave = None
_saldo = 100000  
def obtener_clave():
    return _clave

def establecer_clave(nueva_clave):
    global _clave
    _clave = nueva_clave

def obtener_saldo():
    return _saldo

def actualizar_saldo(nuevo_saldo):
    global _saldo
    _saldo = nuevo_saldo
