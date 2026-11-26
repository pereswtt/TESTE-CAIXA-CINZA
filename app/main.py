from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .models import AuthRequest, PasswordRecoveryRequest
from .supabase import SupabaseAuth

app = FastAPI(
    title="API de Autenticacao Supabase",
    description="API REST para cadastro, login, recuperacao e consulta do usuario autenticado.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_supabase_auth() -> SupabaseAuth:
    return SupabaseAuth(get_settings())


@app.get("/", tags=["Status"])
async def root() -> dict:
    return {
        "name": "API de Autenticacao Supabase",
        "status": "online",
        "documentation": "/docs",
    }


@app.get("/health", tags=["Status"])
async def health() -> dict:
    return {"status": "ok"}


@app.post("/auth/register", tags=["Autenticacao"], status_code=201)
async def register(
    body: AuthRequest,
    auth: SupabaseAuth = Depends(get_supabase_auth),
) -> dict:
    return await auth.signup(body.email, body.password)


@app.post("/auth/login", tags=["Autenticacao"])
async def login(
    body: AuthRequest,
    auth: SupabaseAuth = Depends(get_supabase_auth),
) -> dict:
    return await auth.login(body.email, body.password)


@app.post("/auth/recover", tags=["Autenticacao"])
async def recover(
    body: PasswordRecoveryRequest,
    auth: SupabaseAuth = Depends(get_supabase_auth),
) -> dict:
    await auth.recover(body.email)
    return {"message": "Se o email estiver cadastrado, um link de recuperacao sera enviado."}


@app.get("/auth/me", tags=["Autenticacao"])
async def get_authenticated_user(
    authorization: str = Header(...),
    auth: SupabaseAuth = Depends(get_supabase_auth),
) -> dict:
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=401, detail="Authorization deve usar o formato Bearer <token>")
    return await auth.get_user(token)
