from sqlmodel import Session, select

from src.database.schema.Account import Account
from src.database.schema.Role import Role
from src.utils.security import (
    create_access_token,
    create_refresh_token,
    decode_refresh_token,
    verify_password,
)


class AuthService:
    def login(self, db: Session, identifier: str, password: str) -> dict:
        """
        Login dengan username atau email.
        Kembalikan JWT access token jika berhasil.
        Raise ValueError jika credential salah.
        """
        # Cari account by username atau email
        statement = select(Account).where(
            (Account.username == identifier) | (Account.email == identifier)
        )
        account = db.exec(statement).first()

        # Pesan error dibuat generik agar tidak bocorkan info ke attacker
        if not account:
            raise ValueError("Username/email atau password salah")

        if not verify_password(password, account.password):
            raise ValueError("Username/email atau password salah")

        # Ambil nama role untuk disertakan di token
        role = db.get(Role, account.role_id)
        role_name = role.name if role else "user"

        # Payload JWT — Orang 2 akan pakai "role" dan "sub" ini
        token_data = {
            "sub": str(account.id),
            "username": account.username,
            "role": role_name,
        }

        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer",
        }

    def refresh(self, db: Session, refresh_token: str) -> dict:
        """
        Terbitkan access token baru menggunakan refresh token yang valid.
        Raise ValueError jika refresh token tidak valid.
        """
        try:
            payload = decode_refresh_token(refresh_token)
        except ValueError as e:
            raise ValueError(str(e))

        # Pastikan account masih ada di DB
        account_id = int(payload.get("sub"))
        account = db.get(Account, account_id)
        if not account:
            raise ValueError("Account tidak ditemukan")

        # Ambil role terbaru dari DB
        role = db.get(Role, account.role_id)
        role_name = role.name if role else "user"

        token_data = {
            "sub": str(account.id),
            "username": account.username,
            "role": role_name,
        }

        new_access_token = create_access_token(token_data)
        return {"access_token": new_access_token, "token_type": "bearer"}
