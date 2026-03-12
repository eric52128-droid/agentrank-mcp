# AgentRank MCP Server

Taiwan fastener industry B2B supplier search — built on the [Model Context Protocol](https://modelcontextprotocol.io).

AgentRank lets AI agents search, filter, and compare Taiwan fastener suppliers and products in real time. It covers **16 manufacturers** and **47 products** spanning structural bolts, self-drilling screws, lock nuts, automotive fasteners, and more.

## Quick Start

### Remote (hosted on Vercel)

Add to your MCP client config:

```json
{
  "mcpServers": {
    "agentrank": {
      "url": "https://agentrank-mcp.vercel.app/mcp"
    }
  }
}
```

No API key required. The server runs in stateless HTTP mode — every request is independent.

### Local (stdio)

```bash
pip install fastmcp
cd src
python server.py --stdio
```

## Tools

### `search_suppliers`

Search suppliers by product category, certification, or material.

| Parameter | Type | Example |
|-----------|------|---------|
| `category` | string | `"structural bolt"`, `"self-drilling screw"` |
| `certification` | string | `"ISO-9001"`, `"IATF-16949"`, `"CE"` |
| `material` | string | `"alloy steel"`, `"stainless steel"`, `"SCM435"` |

### `search_products`

Search products by specification, material, size, or category.

| Parameter | Type | Example |
|-----------|------|---------|
| `standard` | string | `"ASTM A325"`, `"JIS B 1186"`, `"DIN 912"` |
| `material` | string | `"alloy steel"`, `"stainless"`, `"bi-metal"` |
| `size` | string | `"M16"`, `"1/2"`, `"#6"` |
| `category` | string | `"structural bolt"`, `"lock nut"` |

### `get_supplier_detail`

Get complete details for one supplier, including full product catalog.

| Parameter | Type | Example |
|-----------|------|---------|
| `supplier_id` | string | `"chun-yu"`, `"boltun"`, `"jingfong"` |

### `compare_suppliers`

Compare 2–3 suppliers side by side on certifications, products, and specialties.

| Parameter | Type | Example |
|-----------|------|---------|
| `supplier_ids` | string | `"chun-yu,san-shing"`, `"jingfong,boltun,shih-hsang-ywa"` |

## Data Coverage

16 Taiwan fastener manufacturers including:

- **Chun Yu Works** — Structural bolts (A325, A490, F10T)
- **San Shing Fastech** — Self-drilling screws
- **JingFong Industry** — Automotive lock nuts, Taiwan Excellence Award winner
- **Boltun Corporation** — Welding nuts, rivet nuts, wind turbine fasteners
- **Tong Hwei Enterprise** — Stainless steel fasteners (THE brand)
- **Taiwan Shan Yin** — Patented fasteners, automotive screws, 30+ export countries
- **Sheh Kai Precision** — Bi-metal self-drilling screws, concrete anchors
- **Fong Prean Industrial** — 100+ patented screw designs, 18 patents

And 8 more: Chang Yi Bolt, Taiwan CMC, Kao Wan Bolt, Zyh Yin, Shih Hsang Ywa, Top Screw Metal, Fu Hui Screw, Fang Sheng Screw (YFS).

## Architecture

- **Runtime:** Python 3.11+ with [FastMCP](https://github.com/jlowin/fastmcp)
- **Transport:** Streamable HTTP (stateless) with JSON responses
- **Hosting:** Vercel serverless functions
- **Data:** Static JSON files (no database required)

## Project Structure

```
├── api/
│   └── main.py            # Vercel entry point (ASGI app)
├── src/
│   └── server.py           # Local server (stdio / streamable-http)
├── data/
│   ├── suppliers.json      # 16 suppliers
│   └── products.json       # 47 products
├── vercel.json
├── pyproject.toml
└── requirements.txt
```

## License

MIT
