"""
Providers = the "plugs" for outside services.

Each file has ONE factory function that builds a LangChain component from settings.
The OpenAI-compatible LangChain clients are configured to call OpenRouter:

    llm.py          get_llm()           → OpenRouter-backed ChatOpenAI
    embeddings.py   get_embeddings()    → OpenRouter-backed OpenAIEmbeddings
    vectorstore.py  get_vector_store()  → Chroma

The rest of the app never creates these objects itself, so changing a model
or a database means editing one function.
"""
