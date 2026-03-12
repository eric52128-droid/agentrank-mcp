# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# AgentRank — 專案指引

## 專案概述
AgentRank 是台灣螺絲產業的 B2B 供應商搜尋 MCP Server。
讓 AI 採購 Agent 能即時搜尋、比較台灣螺絲供應商。

## 現有資源
- AEO Demo 網站已上線: https://aeo-demo-rho.vercel.app
- 已有 2 家供應商數據（春雨工廠、三星科技）
- llms.txt + JSON-LD + OpenAPI spec 模板已完成

## 技術架構
- MCP Server: Python FastMCP 3.x
- 傳輸協議: Streamable HTTP
- 資料庫: SQLite（MVP 階段）
- 部署: Cloudflare Workers 或 Vercel
- 資料格式: JSON-LD (Schema.org Product)

## MCP Server Tool 設計
1. search_suppliers - 按產品類別、認證、材質搜尋供應商
2. search_products - 按規格搜尋產品（標準、材質、尺寸）
3. get_supplier_detail - 取得單一供應商完整資料
4. compare_suppliers - 並排比較 2-3 家供應商

## 程式碼慣例
- 語言: Python 3.11+
- 風格: 用 type hints，docstrings 用英文
- 變數命名: snake_case
- 所有 MCP Tool 回傳 JSON string
- Tool 參數用 flat schema（頂層原始型別，不巢狀）
- Tool 描述要詳細（LLM 靠描述決定何時呼叫）
