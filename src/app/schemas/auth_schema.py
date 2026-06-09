from pydantic import BaseModel
from app.enums.member_enum import MemberProvider
from app.schemas.member_schema import MemberClaimsDTO



# DTO
class JwtTokenDTO(BaseModel):
  access_token: str | None=None
  refresh_token: str | None=None


class AuthContextDTO(BaseModel):
  member_claims: MemberClaimsDTO
  tokens: JwtTokenDTO
