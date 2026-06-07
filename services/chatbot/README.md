# AI Chatbot Service

## Responsibility
- Conversational shopping assistant
- Session management, prompt orchestration, and tool calling
- Product Q&A, order status help, and guided checkout support

## APIs
- `POST /chat/sessions`
- `POST /chat/messages`
- `GET /chat/sessions/{id}`

## Database
- PostgreSQL for sessions and conversation state
- Vector DB for semantic memory and retrieval context

## Communication
- REST for client-facing chat
- gRPC for internal orchestrated calls
- Consumes product, order, shipping, search, and recommendation events
- Uses an Anti-Corruption Layer for LLM provider integration
