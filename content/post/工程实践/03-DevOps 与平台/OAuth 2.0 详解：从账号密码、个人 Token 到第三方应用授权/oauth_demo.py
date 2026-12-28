# /// script
# requires-python = ">=3.10"
# dependencies = ["oauthlib==3.3.1"]
# ///
"""单进程 OAuth 2.0 教学实验。无网络、无真实用户、无持久化，请勿部署。"""
import json
import secrets
import time
from types import SimpleNamespace
from urllib.parse import urlencode

from oauthlib.oauth2 import RequestValidator, WebApplicationClient, WebApplicationServer

CLIENT = "demo-app"  # 预注册的公开客户端
CALLBACK = "https://assistant.example.com/callback"
API = "https://ship.example.com/api"
SCOPE = "shipments:read"
GRANTS = {"甲": {"A"}, "乙": {"B"}, "主管": {"A", "B"}}
ROWS = [("A", 3), ("A", 5), ("B", 12)]  # 销售编码、箱数


class Registry(RequestValidator):
    """模拟授权服务器的客户端注册、授权码和令牌存储。仅支持单线程顺序调用。"""

    def __init__(self):
        self.codes = {}
        self.tokens = {}

    def validate_client_id(self, client_id, request):
        if client_id != CLIENT:
            return False
        request.client = SimpleNamespace(client_id=CLIENT)
        return True

    def client_authentication_required(self, request):
        return False  # 本实验只登记了一个公开客户端，无客户端密钥

    def authenticate_client_id(self, client_id, request):
        return self.validate_client_id(client_id, request)

    def validate_redirect_uri(self, client_id, redirect_uri, request):
        return redirect_uri == CALLBACK

    def get_default_redirect_uri(self, client_id, request):
        return None  # 必须显式传入

    def validate_response_type(self, client_id, response_type, client, request):
        return (response_type == "code" and request.resource == API
                and request.code_challenge_method == "S256")

    def validate_grant_type(self, client_id, grant_type, client, request):
        return grant_type == "authorization_code" and request.resource == API

    def validate_scopes(self, client_id, scopes, client, request):
        return set(scopes) == {SCOPE}

    def get_default_scopes(self, client_id, request):
        return []

    def is_pkce_required(self, client_id, request):
        return True

    def save_authorization_code(self, client_id, code, request):
        self.codes[code["code"]] = SimpleNamespace(
            client=client_id, redirect=request.redirect_uri, user=request.user,
            scopes=request.scopes, challenge=request.code_challenge,
            expires=time.monotonic() + 60,
        )

    def validate_code(self, client_id, code, client, request):
        item = self.codes.get(code)
        if not item or item.client != client_id or item.expires <= time.monotonic():
            return False
        request.user, request.scopes = item.user, item.scopes
        return True

    def get_code_challenge(self, code, request):
        return self.codes[code].challenge

    def get_code_challenge_method(self, code, request):
        return "S256"

    def confirm_redirect_uri(self, client_id, code, redirect_uri, client, request):
        return self.codes[code].redirect == redirect_uri

    def invalidate_authorization_code(self, client_id, code, request):
        self.codes.pop(code, None)

    def save_bearer_token(self, token, request):
        self.tokens[token["access_token"]] = SimpleNamespace(
            user=request.user, scopes=set(request.scopes), audience=request.resource,
            expires=time.monotonic() + token["expires_in"],
        )


db = Registry()
server = WebApplicationServer(db, token_expires_in=900)
server.auth_grant.refresh_token = False


def connect(employee):
    # 模拟客户端为这一次连接保存 state 和 verifier。
    client = WebApplicationClient(CLIENT)
    state = secrets.token_urlsafe(32)
    verifier = client.create_code_verifier(64)
    challenge = client.create_code_challenge(verifier, "S256")
    uri = client.prepare_request_uri(
        "https://auth.example.com/authorize", redirect_uri=CALLBACK,
        scope=[SCOPE], state=state, code_challenge=challenge,
        code_challenge_method="S256", resource=API,
    )
    # 模拟授权页已用出货系统会话确认员工身份，员工同意授予所列权限。
    scopes, _ = server.validate_authorization_request(uri)
    headers, _, status = server.create_authorization_response(
        uri, scopes=scopes, credentials={"user": employee}
    )
    assert status == 302
    callback = headers["Location"]
    assert callback.split("?", 1)[0] == CALLBACK
    code = client.parse_request_uri_response(callback, state=state)["code"]

    body = urlencode(dict(grant_type="authorization_code", client_id=CLIENT,
                          redirect_uri=CALLBACK, code=code, code_verifier=verifier,
                          resource=API))
    _, payload, status = server.create_token_response(
        "https://auth.example.com/token", http_method="POST", body=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    assert status == 200, status
    result = json.loads(payload)
    assert "refresh_token" not in result and code not in db.codes
    return result["access_token"]


def query(token, sales=None):
    # 本例两个服务共用内存。实际部署用受保护的内省接口或验证签名令牌。
    identity = db.tokens.get(token)
    if (not identity or identity.expires <= time.monotonic()
            or identity.audience != API):
        return 401, None
    if SCOPE not in identity.scopes or identity.user not in GRANTS:
        return 403, None
    allowed = GRANTS[identity.user]
    wanted = allowed if sales is None else set(sales)
    if not wanted <= allowed:
        return 403, None
    return 200, sum(boxes for owner, boxes in ROWS if owner in wanted)


if __name__ == "__main__":
    a, b, manager = map(connect, ("甲", "乙", "主管"))

    def check(label, result, expected):
        assert result == expected, (label, result)
        status, total = result
        print(label, status, f"{total} 箱" if total is not None else "拒绝")

    check("甲查全部", query(a), (200, 8))
    check("乙查全部", query(b), (200, 12))
    check("主管查全部", query(manager), (200, 20))
    check("甲指定乙", query(a, ["B"]), (403, None))
    check("主管指定乙", query(manager, ["B"]), (200, 12))
    GRANTS["主管"].remove("B")
    check("主管调岗后", query(manager), (200, 8))
    del db.tokens[a]
    check("撤销甲的令牌后", query(a), (401, None))
