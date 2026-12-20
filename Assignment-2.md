# Problem Statement — Assignment 2

**Yatharth Ganeshe | BCA | Amity University Mumbai**

## 1. Self-assessment in LLM, Deep Learning, AI and ML

The rating scale is:
- **A:** Can code independently.
- **B:** Can code under supervision.
- **C:** Have little or no understanding.

| Area | Proposed rating | Reason |
|---|:---:|---|
| Large Language Models (LLM) | C | I am at an introductory stage and have not established independent LLM implementation skills. |
| Deep Learning | C | I am developing my understanding of neural networks and need further practical experience. |
| Artificial Intelligence (AI) | B | My cybersecurity projects have exposed me to applied AI concepts; I am still developing implementation skills. |
| Machine Learning (ML) | B | I have worked on ML-oriented cybersecurity projects and am building confidence in model implementation and evaluation. |

These ratings are a conservative self-assessment proposed for confirmation against my actual coding ability.

## 2. Key architectural components of an LLM-based chatbot

An LLM-based chatbot combines a user interface, backend services, a language model and, when domain-specific information is required, a retrieval system.

### Architecture

```mermaid
flowchart TD
    U["User / Chat Interface"] --> B["Backend API and Session Manager"]
    B --> O["Orchestration and Input Validation"]
    O --> E["Query Embedding"]
    E --> V[("Vector Database")]
    V --> R["Relevant Document Chunks"]
    R --> P["Prompt Builder"]
    O --> P
    P --> L["Large Language Model"]
    L --> G["Response Validation and Safety Checks"]
    G --> U
    D["Trusted Knowledge Documents"] --> C["Cleaning and Chunking"]
    C --> M["Embedding Model"]
    M --> V
    B <--> H[("Conversation History")]
```

### Main components

| Component | Responsibility |
|---|---|
| Chat interface | Accepts user questions and displays generated responses. |
| Backend API | Handles requests, authentication, sessions and communication between services. |
| Orchestration layer | Coordinates retrieval, prompt construction, LLM calls and error handling. |
| LLM | Generates a response using the instructions, user query and available context. |
| Embedding model | Converts text into numerical vectors for semantic retrieval. |
| Vector database | Stores document embeddings and associated metadata for similarity search. |
| Knowledge ingestion | Cleans, divides and indexes trusted documents for retrieval. |
| Session storage | Maintains relevant conversation history without exceeding context limits. |
| Security and monitoring | Controls access, limits sensitive data exposure, records operational metrics and monitors response quality. |

### High-level approach

1. Collect trusted knowledge documents, clean them and divide long documents into meaningful chunks.
2. Generate embeddings for those chunks and store the vectors, source references and metadata in a vector database.
3. When a user asks a question, validate the request and retrieve relevant conversation context.
4. Generate an embedding for the question using the same compatible embedding model.
5. Retrieve the most relevant authorized chunks from the vector database.
6. Construct a prompt containing the question, relevant history, retrieved evidence and instructions.
7. Send the prompt to the LLM and generate a response grounded in the retrieved evidence.
8. Apply response checks, include source references when appropriate and return the answer to the user.

This approach is called **Retrieval-Augmented Generation (RAG)**. It is useful when a chatbot needs access to an organization's own documents without retraining an LLM. Retrieval is optional for a simple general-purpose chatbot. RAG can improve grounding but does not guarantee accuracy, so the chatbot should acknowledge uncertainty and be evaluated for relevance, faithfulness, latency and security.

## 3. Vector databases and practical selection

### What is a vector database?

A vector database stores and indexes high-dimensional numerical representations known as embeddings. An embedding model converts text or other supported data into a vector that represents learned characteristics of the input.

Unlike ordinary keyword matching, vector similarity search can find content with related meaning even when the wording differs. A search typically compares the query vector against indexed document vectors using an appropriate metric, such as cosine similarity, dot product or Euclidean distance.

For example, a query about suspicious emails may retrieve guidance on phishing even if a document does not contain the exact words of the query.

### Hypothetical problem: Cybersecurity knowledge assistant

Consider an internal chatbot that helps authorized IT staff find information in security policies, incident response playbooks, vulnerability advisories and technical documentation.

**Proposed database: Qdrant.**

I would choose Qdrant for this hypothetical system because it combines vector search with structured metadata filtering. This allows relevant information to be retrieved while applying constraints such as document type, source, review status and access group.

| Selection criterion | Reason |
|---|---|
| Semantic search | Supports similarity-based retrieval of related security documentation. |
| Metadata filtering | Allows relevant documents to be selected using additional structured conditions. |
| Similarity metrics | Supports cosine similarity and other metrics; the choice must match the embedding model. |
| Deployment flexibility | An open-source, self-hosted deployment is suitable for a prototype involving internal documentation. |
| Integration | Supports programmatic access, making it practical for use in a Python RAG application. |

### Proposed implementation

- Index approved documentation in Qdrant as text chunks with embeddings and metadata.
- Embed each incoming question and retrieve the top relevant results subject to server-enforced authorization filters.
- Supply the retrieved excerpts to the LLM with instructions to cite sources and avoid unsupported claims.
- Evaluate retrieval quality and response accuracy on representative questions before deployment.

Access filters must be enforced by the backend rather than trusting user-provided filter values. Sensitive documents should be protected through appropriate authentication, authorization, encryption and retention policies. Self-hosting also requires infrastructure maintenance, backups and capacity planning.

### References

- Qdrant collections and similarity metrics: https://qdrant.tech/documentation/manage-data/collections/
- Qdrant metadata and payload: https://qdrant.tech/documentation/concepts/payload/
- Qdrant filtering: https://qdrant.tech/documentation/search/filtering/
