from uuid import uuid4

from fastapi import Depends, FastAPI, status
from fastapi.responses import HTMLResponse

from app.auth import require_api_key
from app.schemas import FinancialRecordIn, FinancialRecordOut, HealthResponse


app = FastAPI(
    title="Financial Data Interoperability Demo API",
    description=(
        "Educational mock API for exchanging validated financial records. "
        "It does not connect to real financial or government systems."
    ),
    version="1.0.0",
)


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home() -> str:
    """Small, dependency-free welcome page for the local API demo."""
    return """
<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Interoperability Lab</title>
<style>
:root{color-scheme:dark;font-family:Inter,Segoe UI,sans-serif;background:#10151d;color:#f1eee4}
*{box-sizing:border-box}body{margin:0}.nav{display:flex;justify-content:space-between;padding:22px 7%;border-bottom:1px solid #30353d}
.brand{font-weight:750;letter-spacing:.03em}.brand span{color:#d9b85b}.wrap{max-width:1040px;margin:auto;padding:80px 24px}
.kicker{font-size:11px;letter-spacing:.17em;color:#d9b85b;font-weight:700}.hero{max-width:720px}
h1{font-size:clamp(38px,7vw,68px);line-height:1.03;letter-spacing:-.05em;margin:18px 0}
p{color:#b7bbc3;line-height:1.75}.actions{display:flex;gap:12px;margin:28px 0}
a.btn{padding:13px 17px;border-radius:7px;text-decoration:none;font-weight:700;font-size:13px}
.primary{background:#d9b85b;color:#15191e}.secondary{border:1px solid #555b64;color:#f0eddf}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:58px}
.card{border:1px solid #353b44;background:#171d27;border-radius:12px;padding:20px}.card b{color:#e2c76e}
pre{white-space:pre-wrap;background:#0b1017;border:1px solid #343941;border-radius:9px;padding:18px;color:#d6d9d3;font-size:12px}
.notice{margin-top:30px;padding:15px 18px;border-left:3px solid #d9b85b;background:#191e27;font-size:12px}
footer{border-top:1px solid #30353d;padding:22px 7%;color:#9298a2;font-size:11px}
@media(max-width:700px){.wrap{padding-top:55px}.grid{grid-template-columns:1fr}.actions{flex-wrap:wrap}}
</style></head><body><nav class="nav"><div class="brand">FINANCIAL DATA <span>INTEROPERABILITY LAB</span></div><a class="btn secondary" href="/docs">Open API docs ↗</a></nav>
<main class="wrap"><section class="hero"><div class="kicker">A LOCAL, EDUCATIONAL API DEMO</div><h1>Make data exchange easier to understand.</h1>
<p>Explore a small example of authenticated requests, structured JSON, and schema validation. Use the interactive docs to try the endpoints on your own machine.</p>
<div class="actions"><a class="btn primary" href="/docs">Explore endpoints →</a><a class="btn secondary" href="/redoc">Read the API reference</a></div></section>
<section class="grid"><article class="card"><b>01 · Authenticate</b><p>Send the local demo key in the X-API-Key header.</p></article><article class="card"><b>02 · Validate</b><p>Submit a record that matches the documented Pydantic schema.</p></article><article class="card"><b>03 · Inspect</b><p>Receive a generated identifier and a validated response.</p></article></section>
<div class="notice"><b>Demo boundary:</b> this mock service does not connect to real financial, bank, payment, or government systems. Do not submit real account or customer data.</div>
<h2 style="margin-top:44px">Example request shape</h2><pre>POST /v1/financial-records
Content-Type: application/json
X-API-Key: &lt;local demo key&gt;

{ "provider_id": "demo-credit-union",
  "account_reference": "SYNTHETIC-001",
  "currency": "KES", "balance": 12500.50,
  "as_of": "2026-11-30T12:00:00Z" }</pre></main>
<footer>Financial Data Interoperability Lab · Local educational prototype</footer></body></html>
"""


@app.get("/health", response_model=HealthResponse, tags=["system"])
def health_check() -> HealthResponse:
    return HealthResponse()


@app.post(
    "/v1/financial-records",
    response_model=FinancialRecordOut,
    status_code=status.HTTP_201_CREATED,
    tags=["financial-data"],
    dependencies=[Depends(require_api_key)],
)
def submit_financial_record(payload: FinancialRecordIn) -> FinancialRecordOut:
    """Validate and acknowledge a synthetic financial record."""
    return FinancialRecordOut(**payload.model_dump(), record_id=uuid4())
