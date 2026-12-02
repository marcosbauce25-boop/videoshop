from urllib.parse import urlparse
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, HttpUrl

app = FastAPI(title="Videoloja API", version="0.1.0")

# Protótipo público: restrinja os domínios permitidos antes de uso em produção.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ResolveRequest(BaseModel):
    url: HttpUrl

def detect_store(url: str):
    host = (urlparse(url).hostname or "").lower()
    if "shopee." in host:
        return "shopee"
    if host == "meli.la" or    host.endswith(".meli.la"):
            return "mercado_livre"                         
    if "mercadolivre." in host or "mercadolibre." in host:
        return "mercado_livre"
    if "amazon." in host:
        return "amazon"
    return None

@app.get("/")
def root():
    return {"app": "Videoloja API", "status": "online", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/v1/products/resolve")
def resolve_product(payload: ResolveRequest):
    url = str(payload.url)
    store = detect_store(url)
    if not store:
        raise HTTPException(status_code=400, detail="Loja não reconhecida. Use Shopee, Mercado Livre ou Amazon.")
    return {
        "store": store,
        "url": url,
        "status": "identified",
        "message": "Loja identificada. A obtenção automática dos dados e a geração de vídeo ainda não estão implementadas."
    }
