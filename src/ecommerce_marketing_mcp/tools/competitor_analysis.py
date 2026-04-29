from mcp.types import Tool, TextContent
from pydantic import BaseModel


class CompetitorInput(BaseModel):
    my_product: str
    my_price: float
    my_features: list[str]
    competitors: list[dict]  # [{name, price, features}]
    market: str = "España"


TOOL_DEFINITION = Tool(
    name="analyze_competitors",
    description="Analiza tu producto frente a la competencia e identifica ventajas competitivas, gaps de precio y oportunidades de posicionamiento.",
    inputSchema=CompetitorInput.model_json_schema(),
)


def run(args: dict) -> list[TextContent]:
    data = CompetitorInput(**args)
    my_features_str = "\n".join(f"- {f}" for f in data.my_features)

    competitors_str = ""
    for c in data.competitors:
        name = c.get("name", "Competidor")
        price = c.get("price", "N/A")
        feats = c.get("features", [])
        feats_str = "\n  ".join(f"- {f}" for f in feats)
        competitors_str += f"\n{name} | Precio: {price}€\n  {feats_str}\n"

    prompt = f"""Eres un analista de mercado ecommerce. Realiza un analisis competitivo detallado.

MI PRODUCTO: {data.my_product}
MI PRECIO: {data.my_price}€
MIS CARACTERISTICAS:
{my_features_str}

COMPETIDORES:
{competitors_str}

MERCADO: {data.market}

Entrega el analisis en este formato:

## TABLA COMPARATIVA
[tabla markdown con producto, precio, caracteristicas principales]

## VENTAJAS COMPETITIVAS
[mis puntos fuertes vs competencia]

## DESVENTAJAS / GAPS
[donde la competencia me supera]

## POSICIONAMIENTO RECOMENDADO
[como debo posicionar mi producto]

## ESTRATEGIA DE PRECIO
[si debo ajustar precio, justificacion]

## OPORTUNIDADES DE MERCADO
[nichos o segmentos no cubiertos por la competencia]
"""
    return [TextContent(type="text", text=prompt)]
