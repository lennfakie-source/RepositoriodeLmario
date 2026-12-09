import socket
import ssl

HOST = '192.168.12.11'  # IP del servidor al que te vas a conectar
PORT = 4001

# Creamos el contexto TLS para el cliente confiando en el certificado del servidor
contexto = ssl.create_default_context(
    purpose=ssl.Purpose.SERVER_AUTH,  
    cafile='certificado.pem'
)
# Nota: Si usas certificados autofirmados de prueba, a veces se desactiva 
# la verificación estricta con: contexto.check_hostname = False y contexto.verify_mode = ssl.CERT_NONE

try:
    with socket.create_connection((HOST, PORT)) as conexion:
        with contexto.wrap_socket(
            conexion,
            server_hostname='seguridad.com'  # Debe coincidir con el Common Name (CN) configurado en tu certificado
        ) as cliente:
            print('Conexión realizada con éxito al servidor TLS')
            
            mensaje = 'conexión segura enviada desde el cliente.......\n'  
            cliente.sendall(mensaje.encode('utf-8'))

            print("Mensaje enviado al servidor TLS")

except Exception as e:
    print("Error al conectar con el servidor TLS:", e)