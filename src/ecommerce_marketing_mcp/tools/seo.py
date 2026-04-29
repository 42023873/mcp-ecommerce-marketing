from mcp.types import Tool, TextContent
from pydantic import BaseModel


class SEOInput(BaseModel):
    product_name: str
    category: str
    main_keyword: str
    secondary_keywords: list[str] = []
    existing_description: str = ""
    language: str = "es"


TOOL_DEFINITION = Tool(
    name="optimize_product_seo",
    description="Optimiza una ficha de producto para SEO: title tag, meta description, H1, keywords semanticas y estructura de contenido.",
    inputSchema=SEOInput.model_json_schema(),
)


def run(args: dict) -> list[TextContent]:
    data = SEOInput(**args)
    secondary_str = ", ".join(data.secondary_keywords) if data.secondary_keywords else "ninguna proporcionada"
    existing = f"\nDescripcion existente:\n{data.existing_description}" if data.existing_description else ""

    prompt = f"""Eres un experto en SEO para ecommerce. Optimiza esta ficha de producto para posicionar en Google.

Producto: {data.product_name}
Categoria: {data.category}
Keyword principal: {data.main_keyword}
Keywords secundarias: {secondary_str}
Idioma: {data.language}{existing}

Entrega el analisis SEO completo:

## TITLE TAG (50-60 caracteres, incluye keyword principal):
[title]

## META DESCRIPTION (150-160 caracteres, incluye keyword y CTA):
[meta description]

## H1 OPTIMIZADO:
[h1]

## KEYWORDS SEMANTICAS LSI RECOMENDADAS:
[lista de 10 keywords relacionadas que debes incluir en el contenido]

## ESTRUCTURA DE CONTENIDO RECOMENDADA:
[H2s y H3s sugeridos con enfoque SEO]

## DESCRIPCION OPTIMIZADA (usa keywords de forma natural):
[descripcion reescrita u original mejorada]

## DATOS ESTRUCTURADOS (Schema.org JSON-LD para producto):
```json
[schema markup]
```

## CHECKLIST SEO:
- [ ] Keyword en title
- [ ] Keyword en H1
- [ ] Keyword en primeros 100 caracteres
- [ ] Imagenes con alt text
- [ ] URL amigable
- [ ] Reviews habilitadas
"""
    return [TextContent(type="text", text=prompt)]
