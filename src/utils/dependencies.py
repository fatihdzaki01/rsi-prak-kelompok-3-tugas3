from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlmodel import Session

from src.database.connection import get_session
from src.database.schema.Account import Account
from src.database.schema.Role import Role
from src.utils.security import decode_access_token

# Scheme untuk membaca Bearer token dari header Authorization
bearer_scheme = HTTPBearer()


def get_current_account(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_session),
) -> Account:
    """
    Dependency: ambil account yang sedang login dari JWT token.

    - Membaca token dari header `Authorization: Bearer <token>`
    - Mendecode token menggunakan `decode_access_token` dari security.py (milik Orang 1)
    - Mengambil account dari database berdasarkan `sub` (account id) dalam payload
    - Digunakan di semua endpoint yang membutuhkan login

    Raises:
        HTTP 401: Jika token tidak valid atau sudah kadaluarsa
        HTTP 404: Jika account tidak ditemukan di database
    """
    token = credentials.credentials
    try:
        payload = decode_access_token(token)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token tidak valid atau sudah kadaluarsa",
            headers={"WWW-Authenticate": "Bearer"},
        )

    account_id = int(payload.get("sub"))
    account = db.get(Account, account_id)
    if not account:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account tidak ditemukan",
        )
    return account


def require_admin(
    current_account: Account = Depends(get_current_account),
    db: Session = Depends(get_session),
) -> Account:
    """
    Dependency: pastikan account yang login memiliki role Admin.

    - Memanggil `get_current_account` untuk autentikasi terlebih dahulu
    - Mengambil nama role dari tabel `roles` menggunakan `role_id` secara eksplisit
      (menghindari masalah lazy-loading SQLModel yang bisa membuat `.role` bernilai None)
    - Digunakan di endpoint yang hanya boleh diakses oleh Admin

    Raises:
        HTTP 403: Jika role account bukan "admin"
    """
    # Ambil role secara eksplisit dari DB untuk menghindari masalah lazy-loading
    role = db.get(Role, current_account.role_id)
    role_name = role.name if role else ""

    if role_name.lower() != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Akses ditolak. Hanya Admin yang diizinkan.",
        )
    return current_account


def require_user(
    current_account: Account = Depends(get_current_account),
) -> Account:
    """
    Dependency: pastikan account sudah login (role apapun, admin atau user biasa).

    - Alias yang lebih eksplisit dari `get_current_account`
    - Digunakan di endpoint yang boleh diakses semua user yang sudah login

    Returns:
        Account yang sedang login
    """
    return current_account
