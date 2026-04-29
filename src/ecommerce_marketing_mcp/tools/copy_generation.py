from mcp.types import Tool, TextContent
from pydantic import BaseModel


class ProductCopyInput(BaseModel):
    product_name: str
    category: str
    key_features: list[str]
    target_audience: str
    tone: str = "persuasivo"
    platform: str = "tienda online"


TOOL_DEFINITION = Tool(
    name="generate_product_copy",
    description="Genera copy persuasivo para fichas de producto en ecommerce: titulo, descripcion corta, descripcion larga y bullet points.",
    inputSchema=ProductCopyInput.model_json_schema(),
)


def run(args: dict) -> list[TextContent]:
    data = ProductCopyInput(**args)
    features_list = "\n".join(f"- {f}" for f in data.key_features)

    prompt = f"""Eres un copywriter experto en ecommerce. Genera copy de alta conversion para el siguiente producto:

Producto: {data.product_name}
Categoria: {data.category}
Caracteristicas clave:
{features_list}
Audiencia objetivo: {data.target_audience}
Tono: {data.tone}
Plataforma: {data.platform}

Entrega en este formato exacto:

TITULO (max 80 caracteres):
[titulo]

DESCRIPCION CORTA (max 160 caracteres):
[descripcion]

DESCRIPCION LARGA (200-300 palabras, orientada a beneficios):
[descripcion]

BULLET POINTS (5 puntos, empezando con verbo de accion):
- [punto 1]
- [punto 2]
- [punto 3]
- [punto 4]
- [punto 5]

LLAMADA A LA ACCION:
[CTA]
"""
    return [TextContent(type="text", text=prompt)]
