from mcp.types import Tool, TextContent
from pydantic import BaseModel
from typing import Literal


class SocialAdsInput(BaseModel):
    brand_name: str
    product: str
    target_audience: str
    budget_monthly: float
    platforms: list[Literal["instagram", "facebook", "tiktok", "google", "pinterest"]]
    goal: Literal["awareness", "trafico", "conversiones", "retargeting"]
    usp: str  # unique selling proposition


TOOL_DEFINITION = Tool(
    name="plan_social_ads_strategy",
    description="Crea una estrategia de redes sociales y ads para ecommerce: calendario de contenido, estructura de campanas, copies para anuncios y segmentacion de audiencias.",
    inputSchema=SocialAdsInput.model_json_schema(),
)


def run(args: dict) -> list[TextContent]:
    data = SocialAdsInput(**args)
    platforms_str = ", ".join(data.platforms)

    prompt = f"""Eres un estratega de performance marketing y social media para ecommerce. Crea una estrategia completa.

Marca: {data.brand_name}
Producto: {data.product}
Audiencia objetivo: {data.target_audience}
Presupuesto mensual: {data.budget_monthly}€
Plataformas: {platforms_str}
Objetivo principal: {data.goal}
Propuesta unica de valor (USP): {data.usp}

---

## 1. DISTRIBUCION DE PRESUPUESTO POR PLATAFORMA
[tabla con % y euros por plataforma, justificacion]

## 2. ESTRUCTURA DE CAMPANAS
[para cada plataforma: campanas, conjuntos de anuncios, segmentacion]

## 3. COPIES PARA ANUNCIOS (3 variaciones por plataforma)

### Para cada plataforma seleccionada:
**Hook (primeras palabras/segundos):**
[3 hooks diferentes]

**Cuerpo del anuncio:**
[copy completo]

**CTA:**
[opciones de CTA]

## 4. CALENDARIO DE CONTENIDO ORGANICO — 4 SEMANAS
[tabla: semana | dia | tipo de contenido | formato | caption | hashtags]

## 5. SEGMENTACION DE AUDIENCIAS
- Audiencia fria: [intereses, comportamientos, demograficos]
- Audiencia tibia: [visitantes web, engagement]
- Audiencia caliente: [compradores, retargeting]
- Lookalike recomendado: [basado en que fuente]

## 6. KPIS Y METRICAS OBJETIVO
[por plataforma y objetivo: CPM, CPC, CTR, ROAS, CPA esperados]

## 7. PLAN DE PRUEBAS A/B
[que testear en los primeros 30 dias]
"""
    return [TextContent(type="text", text=prompt)]
