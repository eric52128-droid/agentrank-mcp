"""AgentRank MCP Server — Vercel serverless deployment (HTTP/SSE)."""

import json
from pathlib import Path
from fastmcp import FastMCP
from starlette.middleware.cors import CORSMiddleware

mcp = FastMCP(
    "AgentRank",
    instructions=(
        "AgentRank helps AI procurement agents search and compare "
        "Taiwan fastener suppliers. Use search_suppliers to find suppliers "
        "by certification or category, search_products to find products by "
        "spec, get_supplier_detail for full info, and compare_suppliers "
        "to compare side-by-side."
    ),
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _load_suppliers() -> list[dict]:
    return json.loads((DATA_DIR / "suppliers.json").read_text(encoding="utf-8"))


def _load_products() -> list[dict]:
    return json.loads((DATA_DIR / "products.json").read_text(encoding="utf-8"))


@mcp.tool()
def search_suppliers(
    category: str = "",
    certification: str = "",
    material: str = "",
) -> str:
    """Search Taiwan fastener suppliers by product category, certification, or material.

    Args:
        category: Product category keyword, e.g. "structural bolt", "self-drilling screw".
        certification: Certification name, e.g. "ISO-9001", "IATF-16949", "CE".
        material: Material keyword, e.g. "alloy steel", "stainless steel", "SCM435".

    Returns:
        JSON array of matching suppliers with their basic info and product list.
    """
    suppliers = _load_suppliers()
    products = _load_products()

    if not category and not certification and not material:
        return json.dumps(suppliers, ensure_ascii=False)

    cat_lower = category.lower()
    cert_upper = certification.upper()
    mat_lower = material.lower()

    results = []
    for sup in suppliers:
        match = True

        if cat_lower:
            sup_products = [p for p in products if p["supplier_id"] == sup["id"]]
            cat_match = any(
                cat_lower in p["category"].lower()
                or cat_lower in p["name"].lower()
                or cat_lower in p.get("bolt_type", "").lower()
                for p in sup_products
            )
            if not cat_match:
                match = False

        if cert_upper:
            if not any(cert_upper in c for c in sup["certifications"]):
                match = False

        if mat_lower:
            sup_products = [p for p in products if p["supplier_id"] == sup["id"]]
            mat_match = any(
                mat_lower in p["material"].lower() for p in sup_products
            )
            if not mat_match:
                match = False

        if match:
            results.append(sup)

    return json.dumps(results, ensure_ascii=False)


@mcp.tool()
def search_products(
    standard: str = "",
    material: str = "",
    size: str = "",
    category: str = "",
) -> str:
    """Search fastener products by specification, material, size, or category.

    Args:
        standard: Product standard, e.g. "ASTM A325", "JIS B 1186", "SAE J78".
        material: Material keyword, e.g. "alloy steel", "stainless", "SCM435".
        size: Size keyword, e.g. "M16", "1/2", "#6".
        category: Category keyword, e.g. "structural bolt", "self-drilling".

    Returns:
        JSON array of matching products with full specifications.
    """
    products = _load_products()

    std_lower = standard.lower()
    mat_lower = material.lower()
    size_lower = size.lower()
    cat_lower = category.lower()

    if not std_lower and not mat_lower and not size_lower and not cat_lower:
        return json.dumps(products, ensure_ascii=False)

    results = []
    for p in products:
        match = True

        if std_lower and std_lower not in p["standard"].lower():
            match = False
        if mat_lower and mat_lower not in p["material"].lower():
            match = False
        if size_lower and size_lower not in p["size_range"].lower():
            match = False
        if cat_lower and (
            cat_lower not in p["category"].lower()
            and cat_lower not in p["name"].lower()
        ):
            match = False

        if match:
            results.append(p)

    return json.dumps(results, ensure_ascii=False)


@mcp.tool()
def get_supplier_detail(supplier_id: str) -> str:
    """Get complete details for a single supplier, including all products.

    Args:
        supplier_id: Supplier ID, e.g. "chun-yu" or "san-shing".

    Returns:
        JSON object with supplier info and full product catalog.
    """
    suppliers = _load_suppliers()
    products = _load_products()

    supplier = next((s for s in suppliers if s["id"] == supplier_id), None)
    if not supplier:
        return json.dumps({"error": f"Supplier '{supplier_id}' not found"})

    sup_products = [p for p in products if p["supplier_id"] == supplier_id]
    result = {**supplier, "products": sup_products}
    return json.dumps(result, ensure_ascii=False)


@mcp.tool()
def compare_suppliers(supplier_ids: str) -> str:
    """Compare 2-3 suppliers side by side on certifications, products, and specialties.

    Args:
        supplier_ids: Comma-separated supplier IDs, e.g. "chun-yu,san-shing".

    Returns:
        JSON object with side-by-side comparison of the requested suppliers.
    """
    ids = [s.strip() for s in supplier_ids.split(",")]
    if len(ids) < 2 or len(ids) > 3:
        return json.dumps({"error": "Provide 2-3 supplier IDs separated by commas"})

    suppliers = _load_suppliers()
    products = _load_products()

    comparison = []
    for sid in ids:
        supplier = next((s for s in suppliers if s["id"] == sid), None)
        if not supplier:
            comparison.append({"id": sid, "error": "Not found"})
            continue

        sup_products = [p for p in products if p["supplier_id"] == sid]
        comparison.append(
            {
                "id": supplier["id"],
                "name": supplier["name"],
                "name_zh": supplier["name_zh"],
                "founded": supplier["founded"],
                "certifications": supplier["certifications"],
                "specialties": supplier["specialties"],
                "product_count": len(sup_products),
                "products": [
                    {
                        "sku": p["sku"],
                        "name": p["name"],
                        "standard": p["standard"],
                        "material": p["material"],
                    }
                    for p in sup_products
                ],
            }
        )

    return json.dumps({"comparison": comparison}, ensure_ascii=False)


# Vercel serverless entry point — stateless mode for serverless compatibility
app = mcp.http_app(stateless_http=True, json_response=True)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Mcp-Session-Id"],
)
