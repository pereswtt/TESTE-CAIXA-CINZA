from typing import Any

import httpx
from fastapi import HTTPException

from .config import Settings


class SupabaseAuth:
    def __init__(self, settings: Settings, http_client: httpx.AsyncClient | None = None) -> None:
        self.settings = settings
        self.http_client = http_client

    def _validate_config(self) -> None:
        if not self.settings.supabase_url or not self.settings.supabase_anon_key:
            raise HTTPException(
                status_code=503,
                detail="Supabase nao configurado. Defina SUPABASE_URL e SUPABASE_ANON_KEY.",
            )

    def _headers(self, access_token: str | None = None) -> dict[str, str]:
        return {
            "apikey": self.settings.supabase_anon_key,
            "Authorization": f"Bearer {access_token or self.settings.supabase_anon_key}",
            "Content-Type": "application/json",
        }

    async def _post(self, path: str, payload: dict[str, Any], access_token: str | None = None) -> dict[str, Any]:
        self._validate_config()
        url = f"{self.settings.supabase_url.rstrip('/')}/auth/v1/{path}"
        if self.http_client:
            response = await self.http_client.post(
                url,
                json=payload,
                headers=self._headers(access_token),
            )
        else:
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.post(
                    url,
                    json=payload,
                    headers=self._headers(access_token),
                )
        self._raise_for_supabase(response)
        return response.json()

    async def signup(self, email: str, password: str) -> dict[str, Any]:
        return await self._post("signup", {"email": email, "password": password})

    async def login(self, email: str, password: str) -> dict[str, Any]:
        self._validate_config()
        url = f"{self.settings.supabase_url.rstrip('/')}/auth/v1/token?grant_type=password"
        payload = {"email": email, "password": password}
        if self.http_client:
            response = await self.http_client.post(
                url,
                json=payload,
                headers=self._headers(),
            )
        else:
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.post(url, json=payload, headers=self._headers())
        self._raise_for_supabase(response)
        return response.json()

    async def recover(self, email: str) -> dict[str, Any]:
        return await self._post("recover", {"email": email})

    async def get_user(self, access_token: str) -> dict[str, Any]:
        self._validate_config()
        url = f"{self.settings.supabase_url.rstrip('/')}/auth/v1/user"
        if self.http_client:
            response = await self.http_client.get(
                url,
                headers=self._headers(access_token),
            )
        else:
            async with httpx.AsyncClient(timeout=15.0) as client:
                response = await client.get(url, headers=self._headers(access_token))
        self._raise_for_supabase(response)
        return response.json()

    @staticmethod
    def _raise_for_supabase(response: httpx.Response) -> None:
        if response.is_success:
            return
        try:
            body = response.json()
            detail = body.get("msg") or body.get("message") or body.get("error_description") or body
        except Exception:
            detail = response.text or "Erro ao comunicar com o Supabase"
        raise HTTPException(status_code=response.status_code, detail=detail)
