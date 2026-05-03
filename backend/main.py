from fastapi import FastAPI, HTTPException, Depends, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pymysql
import json
import jwt # NUEVO: Requiere pip install PyJWT
from datetime import datetime, timedelta, timezone

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuración JWT
SECRET_KEY = "mi_clave_secreta_super_segura"
ALGORITHM = "HS256"

def get_db_connection():
    return pymysql.connect(
        host='localhost',
        user='root', 
        password='', 
        database='db_participantes',
        cursorclass=pymysql.cursors.DictCursor
    )

class ParticipanteCreate(BaseModel):
    nombre: str
    email: str
    edad: int
    pais: str
    modalidad: str
    tecnologias: list[str]
    nivel: str
    aceptaTerminos: bool

class LoginData(BaseModel):
    username: str
    password: str

# ---------------------------------------------------------
# NUEVO: Endpoint de Login
# ---------------------------------------------------------
@app.post("/login")
def login(datos: LoginData):
    conexion = get_db_connection()
    try:
        with conexion.cursor() as cursor:
            # Buscamos al usuario. NOTA: En un entorno real la contraseña debería estar hasheada.
            sql = "SELECT id, username, rol FROM usuarios_db WHERE username = %s AND password = %s"
            cursor.execute(sql, (datos.username, datos.password))
            user = cursor.fetchone()

            if not user:
                raise HTTPException(status_code=401, detail="Credenciales incorrectas")

            # Generamos el Token JWT
            expiracion = datetime.now(timezone.utc) + timedelta(hours=2)
            payload = {
                "sub": user["username"],
                "rol": user["rol"],
                "exp": expiracion
            }
            token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

            return {
                "token": token,
                "user": user
            }
    finally:
        conexion.close()

# ---------------------------------------------------------
# NUEVO: Dependencia para validar el Token
# ---------------------------------------------------------
def verificar_token(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token ausente o inválido")
    
    token = authorization.split(" ")[1]
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="El token ha expirado")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Token inválido")

# ---------------------------------------------------------
# Endpoints protegidos (Agregamos Depends(verificar_token))
# ---------------------------------------------------------
@app.get("/participantes")
def obtener_participantes(token_data: dict = Depends(verificar_token)):
    conexion = get_db_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT * FROM participantes")
            resultados = cursor.fetchall()
            for fila in resultados:
                if isinstance(fila['tecnologias'], str):
                    fila['tecnologias'] = json.loads(fila['tecnologias'])
            return resultados
    finally:
        conexion.close()

@app.post("/participantes")
def crear_participante(participante: ParticipanteCreate, token_data: dict = Depends(verificar_token)):
    # Podrías validar aquí si token_data["rol"] == "ADMIN", pero el frontend ya lo bloquea
    if token_data.get("rol") != "ADMIN":
        raise HTTPException(status_code=403, detail="No tienes permisos para crear")

    conexion = get_db_connection()
    try:
        with conexion.cursor() as cursor:
            sql = """
                INSERT INTO participantes 
                (nombre, email, edad, pais, modalidad, tecnologias, nivel, aceptaTerminos) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            tecnologias_json = json.dumps(participante.tecnologias)
            valores = (
                participante.nombre, participante.email, participante.edad,
                participante.pais, participante.modalidad, tecnologias_json,
                participante.nivel, participante.aceptaTerminos
            )
            cursor.execute(sql, valores)
            conexion.commit()
            return {"id": cursor.lastrowid, **participante.model_dump()}
    finally:
        conexion.close()

@app.delete("/participantes/{id}")
def eliminar_participante(id: int, token_data: dict = Depends(verificar_token)):
    if token_data.get("rol") != "ADMIN":
        raise HTTPException(status_code=403, detail="No tienes permisos para eliminar")

    conexion = get_db_connection()
    try:
        with conexion.cursor() as cursor:
            cursor.execute("DELETE FROM participantes WHERE id = %s", (id,))
            conexion.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Participante no encontrado")
            return {"mensaje": "Participante eliminado exitosamente"}
    finally:
        conexion.close()

@app.put("/participantes/{id}")
def actualizar_participante(id: int, participante: ParticipanteCreate, token_data: dict = Depends(verificar_token)):
    if token_data.get("rol") != "ADMIN":
        raise HTTPException(status_code=403, detail="No tienes permisos para actualizar")

    conexion = get_db_connection()
    try:
        with conexion.cursor() as cursor:
            sql = """
                UPDATE participantes 
                SET nombre = %s, email = %s, edad = %s, pais = %s, 
                    modalidad = %s, tecnologias = %s, nivel = %s, aceptaTerminos = %s
                WHERE id = %s
            """
            tecnologias_json = json.dumps(participante.tecnologias)
            valores = (
                participante.nombre, participante.email, participante.edad,
                participante.pais, participante.modalidad, tecnologias_json,
                participante.nivel, participante.aceptaTerminos, id
            )
            cursor.execute(sql, valores)
            conexion.commit()
            
            if cursor.rowcount == 0:
                cursor.execute("SELECT id FROM participantes WHERE id = %s", (id,))
                if not cursor.fetchone():
                    raise HTTPException(status_code=404, detail="Participante no encontrado")
            return {"id": id, **participante.model_dump()}
    finally:
        conexion.close()