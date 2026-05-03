# Sistema de Registro de Eventos Tecnológicos con Seguridad JWT 🔒🚀

Una aplicación Full-Stack profesional para la gestión y registro de participantes. Esta versión evoluciona el proyecto integrando **seguridad robusta**, autenticación basada en **JSON Web Tokens (JWT)** y control de acceso por **roles de usuario**.

## 📌 Características Principales

*   **Autenticación JWT:** Sistema de Login seguro con persistencia de sesión mediante tokens almacenados en `localStorage`.
*   **Control de Acceso por Roles (RBAC):**
    *   **ADMIN:** Acceso total al CRUD (Crear, Editar, Eliminar y Ver).
    *   **CONSULTA (Invitado):** Acceso restringido de solo lectura al listado y filtros.
*   **Rutas Protegidas:** Implementación de un componente `PrivateRoute` que bloquea accesos no autorizados a nivel de enrutamiento.
*   **Persistencia en MySQL:** Gestión de datos relacionales utilizando **MySQL** vía XAMPP.
*   **Frontend Seguro:** Inyección dinámica de headers `Authorization: Bearer <token>` en todas las peticiones a la API.

## 🛠️ Tecnologías Utilizadas

**Frontend:**
*   **React 18** + **TypeScript**.
*   **React Context API:** Doble contexto para gestión de `AuthContext` (Seguridad) y `ParticipantesContext` (Datos).
*   **Tailwind CSS:** Diseño UI/UX moderno y responsive.

**Backend:**
*   **FastAPI** (Python Framework).
*   **PyJWT:** Generación y validación de tokens de seguridad.
*   **SQLModel / PyMySQL:** Integración con MySQL.

---

## ⚙️ Instalación y Ejecución Local

### 1. Configuración de la Base de Datos
1. Inicia **Apache** y **MySQL** desde el Panel de Control de **XAMPP**.
2. Crea una base de datos llamada `eventos_tech`.
3. Verifica la cadena de conexión en el backend: `mysql+pymysql://root@localhost/eventos_tech`.

### 2. Levantar el Backend (API)
```bash
cd backend

# Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar servidor
uvicorn main:app --reload

### 3. Levantar el Frontend (React)

Bash
cd frontend

# Instalar dependencias
pnpm install

# Iniciar servidor de desarrollo
pnpm dev

📁 Estructura del Proyecto
src/
├── components/         # Filtros, ParticipanteCard, Formulario, NavBar
├── context/            # AuthContext (Seguridad) y ParticipantesContext (Datos)
├── models/             # Interfaces de TypeScript (Participante, User)
├── pages/              # LoginPage, ListaPage, FormularioPage, EditarPage
├── routes/             # Lógica de seguridad: PrivateRoute.tsx
├── reducers/           # Gestión de estado complejo con useReducer
└── App.tsx / Home.tsx  # Enrutador con validación de roles

¡Claro! Aquí lo tenés listo en bloque de código Markdown para que lo copies y pegues directamente. Solo tenés que borrar todo el contenido de tu README.md actual y pegar este:Markdown# Sistema de Registro de Eventos Tecnológicos con Seguridad JWT 🔒🚀

Una aplicación Full-Stack profesional para la gestión y registro de participantes. Esta versión evoluciona el proyecto integrando **seguridad robusta**, autenticación basada en **JSON Web Tokens (JWT)** y control de acceso por **roles de usuario**.

## 📌 Características Principales

*   **Autenticación JWT:** Sistema de Login seguro con persistencia de sesión mediante tokens almacenados en `localStorage`.
*   **Control de Acceso por Roles (RBAC):**
    *   **ADMIN:** Acceso total al CRUD (Crear, Editar, Eliminar y Ver).
    *   **CONSULTA (Invitado):** Acceso restringido de solo lectura al listado y filtros.
*   **Rutas Protegidas:** Implementación de un componente `PrivateRoute` que bloquea accesos no autorizados a nivel de enrutamiento.
*   **Persistencia en MySQL:** Gestión de datos relacionales utilizando **MySQL** vía XAMPP.
*   **Frontend Seguro:** Inyección dinámica de headers `Authorization: Bearer <token>` en todas las peticiones a la API.

## 🛠️ Tecnologías Utilizadas

**Frontend:**
*   **React 18** + **TypeScript**.
*   **React Context API:** Doble contexto para gestión de `AuthContext` (Seguridad) y `ParticipantesContext` (Datos).
*   **Tailwind CSS:** Diseño UI/UX moderno y responsive.

**Backend:**
*   **FastAPI** (Python Framework).
*   **PyJWT:** Generación y validación de tokens de seguridad.
*   **SQLModel / PyMySQL:** Integración con MySQL.

---

## ⚙️ Instalación y Ejecución Local

### 1. Configuración de la Base de Datos
1. Inicia **Apache** y **MySQL** desde el Panel de Control de **XAMPP**.
2. Crea una base de datos llamada `eventos_tech`.
3. Verifica la cadena de conexión en el backend: `mysql+pymysql://root@localhost/eventos_tech`.

### 2. Levantar el Backend (API)
```bash
cd backend

# Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar servidor
uvicorn main:app --reload
3. Levantar el Frontend (React)Bashcd frontend

# Instalar dependencias
pnpm install

# Iniciar servidor de desarrollo
pnpm dev
📁 Estructura del ProyectoPlaintextsrc/
├── components/         # Filtros, ParticipanteCard, Formulario, NavBar
├── context/            # AuthContext (Seguridad) y ParticipantesContext (Datos)
├── models/             # Interfaces de TypeScript (Participante, User)
├── pages/              # LoginPage, ListaPage, FormularioPage, EditarPage
├── routes/             # Lógica de seguridad: PrivateRoute.tsx
├── reducers/           # Gestión de estado complejo con useReducer
└── App.tsx / Home.tsx  # Enrutador con validación de roles

👥 Usuarios de Prueba 
Usuario   Contraseña  Rol         Permisos 
admin     1234        ADMINCRUD   Completo
invitado  1234        CONSULTA    Solo lectura

✨ Desarrollado por Sofia Raia 👩‍💻
Estudiante de Programación - 2do Año