# MCP Ecommerce Marketing

Servidor MCP con habilidades de marketing para ecommerce.

## Herramientas disponibles

| Tool | Descripcion |
|------|-------------|
| `generate_product_copy` | Copy persuasivo para fichas de producto |
| `analyze_competitors` | Analisis competitivo de precios y posicionamiento |
| `optimize_product_seo` | SEO para fichas de producto (title, meta, schema) |
| `generate_email_sequence` | Secuencias de email (carrito abandonado, bienvenida, reactivacion) |
| `plan_social_ads_strategy` | Estrategia de redes sociales y publicidad |
| `segment_customers` | Segmentacion RFM y buyer personas |

## Instalacion

```bash
pip install -e .
```

## Uso con Claude Desktop

Agrega esto a tu `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "ecommerce-marketing": {
      "command": "python",
      "args": ["-m", "ecommerce_marketing_mcp.server"]
    }
  }
}
```
