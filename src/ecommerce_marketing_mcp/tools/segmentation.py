from mcp.types import Tool, TextContent
from pydantic import BaseModel


class SegmentationInput(BaseModel):
    brand_name: str
    product_category: str
    avg_order_value: float
    customer_data_available: list[str]  # e.g. ["historial de compras", "edad", "ubicacion", "comportamiento web"]
    business_goal: str
    total_customers_approx: int = 0


TOOL_DEFINITION = Tool(
    name="segment_customers",
    description="Crea una estrategia de segmentacion de clientes para ecommerce: define segmentos RFM, personas de comprador, tacticas por segmento y plan de personalizacion.",
    inputSchema=SegmentationInput.model_json_schema(),
)


def run(args: dict) -> list[TextContent]:
    data = SegmentationInput(**args)
    data_available = ", ".join(data.customer_data_available)
    customers_line = f"\nBase de clientes aproximada: {data.total_customers_approx:,}" if data.total_customers_approx else ""

    prompt = f"""Eres un experto en CRM y segmentacion de clientes para ecommerce. Crea una estrategia de segmentacion completa.

Marca: {data.brand_name}
Categoria de producto: {data.product_category}
Ticket medio: {data.avg_order_value}€
Datos disponibles: {data_available}
Objetivo de negocio: {data.business_goal}{customers_line}

---

## 1. MODELO DE SEGMENTACION RFM
Define los segmentos segun Recencia, Frecuencia y Valor Monetario:

| Segmento | Descripcion | Recencia | Frecuencia | Valor | % estimado |
|----------|-------------|----------|------------|-------|------------|
[completa la tabla con al menos 6 segmentos: Champions, Loyal, At Risk, Lost, New, Potential]

## 2. BUYER PERSONAS (3-4 perfiles)
Para cada persona:
- Nombre y foto tipo
- Datos demograficos
- Motivaciones de compra
- Objeciones principales
- Canal preferido
- Mensaje que resuena

## 3. ESTRATEGIA POR SEGMENTO
Para cada segmento RFM:
- **Tactica principal**
- **Canal de comunicacion**
- **Frecuencia de contacto**
- **Oferta/incentivo recomendado**
- **Metrica de exito**

## 4. PLAN DE PERSONALIZACION
[como personalizar la experiencia web, emails y ads por segmento]

## 5. QUICK WINS (acciones en los proximos 30 dias)
[3-5 acciones concretas de alto impacto basadas en la segmentacion]

## 6. HERRAMIENTAS RECOMENDADAS
[CRM, ESP, CDP u otras herramientas segun el tamano y datos disponibles]
"""
    return [TextContent(type="text", text=prompt)]
