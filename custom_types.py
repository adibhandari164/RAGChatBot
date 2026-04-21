import pydantic

#Writing simple python classes to represent types to be used on codebase.
class RAGChunkandSrc(pydantic.BaseModel):
    chunks:list[str]
    source_id:str=None

class RAGUpsertResult(pydantic.BaseModel):
    ingested:int

class RAGSearchResult(pydantic.BaseModel):
    contexts:list[str]
    sources:list[str]

class RAGQueryResult(pydantic.BaseModel):
    answer:str
    sources:list[str]
    num_contexts:int
