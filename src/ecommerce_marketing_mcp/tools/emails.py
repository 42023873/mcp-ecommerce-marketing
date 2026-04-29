from mcp.types import Tool, TextContent
from pydantic import BaseModel
from typing import Literal


class EmailInput(BaseModel):
    brand_name: str
    product_or_context: str
    customer_name_placeholder: str = "{{nombre}}"
    sequence_type: Literal["carrito_abandonado", "bienvenida", "reactivacion"]
    discount_offer: str = ""
    brand_tone: str = "cercano y profesional"


TOOL_DEFINITION = Tool(
    name="generate_email_sequence",
    description="Genera secuencias de email marketing: carrito abandonado (3 emails), bienvenida (3 emails) o reactivacion de clientes inactivos (3 emails).",
    inputSchema=EmailInput.model_json_schema(),
)


SEQUENCE_CONFIGS = {
    "carrito_abandonado": {
        "title": "SECUENCIA: CARRITO ABANDONADO",
        "emails": [
            ("Email 1 — 1 hora despues (recordatorio suave)", "recordar sin presion, mostrar el producto"),
            ("Email 2 — 24 horas despues (urgencia + social proof)", "urgencia moderada, testimonios o valoraciones"),
            ("Email 3 — 48 horas despues (oferta final)", "ultima oportunidad, descuento si lo hay"),
        ],
    },
    "bienvenida": {
        "title": "SECUENCIA: BIENVENIDA",
        "emails": [
            ("Email 1 — Inmediato (bienvenida calida)", "bienvenida, presentacion de la marca, que esperar"),
            ("Email 2 — Dia 3 (propuesta de valor)", "beneficios clave, bestsellers, guia de inicio"),
            ("Email 3 — Dia 7 (primera compra)", "incentivo para primera compra, garantias, confianza"),
        ],
    },
    "reactivacion": {
        "title": "SECUENCIA: REACTIVACION DE CLIENTES INACTIVOS",
        "emails": [
            ("Email 1 — Te echamos de menos", "tono nostalgico, recordar la relacion, sin presion"),
            ("Email 2 — Novedades que te perdiste", "mostrar nuevos productos o mejoras desde su ultima compra"),
            ("Email 3 — Oferta exclusiva de regreso", "descuento o regalo exclusivo para que vuelva"),
        ],
    },
}


def run(args: dict) -> list[TextContent]:
    data = EmailInput(**args)
    config = SEQUENCE_CONFIGS[data.sequence_type]
    discount_line = f"\nOferta/descuento disponible: {data.discount_offer}" if data.discount_offer else ""

    emails_instructions = ""
    for i, (timing, focus) in enumerate(config["emails"], 1):
        emails_instructions += f"""
### {timing}
Enfoque: {focus}

**Asunto (A/B — 2 opciones):**
[opcion A]
[opcion B]

**Preview text:**
[preview]

**Cuerpo del email:**
[contenido completo en HTML-friendly, con saludo, cuerpo, CTA y firma]

**CTA principal:**
[boton/link]

---
"""

    prompt = f"""Eres un especialista en email marketing para ecommerce. Crea la siguiente secuencia de emails.

Marca: {data.brand_name}
Contexto/Producto: {data.product_or_context}
Placeholder nombre cliente: {data.customer_name_placeholder}
Tono de marca: {data.brand_tone}{discount_line}

# {config["title"]}
{emails_instructions}

Al final incluye:
## METRICAS OBJETIVO POR EMAIL
- Open rate esperado
- CTR esperado
- Momento de envio recomendado
"""
    return [TextContent(type="text", text=prompt)]
