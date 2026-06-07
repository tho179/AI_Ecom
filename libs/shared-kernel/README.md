# Shared Kernel

## Purpose
- Keep only stable and shared reference concepts here
- Use it across Product, Search, Recommendation, Knowledge, and Chatbot contexts when needed

## Suggested contents
- `ProductId`
- `SKU`
- `CategoryId`
- `Currency`
- `Locale`
- Common pagination and identifier contracts

## Rule
- Do not place changing business logic here
- Keep the kernel small to avoid hidden coupling
