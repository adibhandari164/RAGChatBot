You start with installing packages:
uv add 
    fastapi - For backend API calls. We're essentially be calling this API for querying
    inngest - For orchestration
    llama-index-core
    llama-index-readers-file -  read and parse PDF
    python-dotenv - load env variables
    qdrant-client - connect qdrant vector db 
    uvicorn -  run fastapi server
    streamlit - frontend
    openai

1) Your objective is to spin up a backend API that will serve an endpoint
2) While this backend is serving the endpoint, you're interested in monitoring end to end as well: basically do observability. Hence you use inngest for monitoring AI heavy workflows.
3) Adding inngest in fastapi happens in 3 ways:
    a) Create an Inngest client, which is used to send events to an Inngest server.
    b) Create an Inngest function, which receives events.
    c) Serve the Inngest endpoint on the FastAPI app.

4) Once done, you spin up the backend using command: uv run uvicorn main:app. With this, the API starts running which means the endpoint function is available to be called.
5) But however we'll have the ingest server which will control the invocation of the inngest function.
6) Hence, we need to run the local inngest dev server using: npx --ignore-scripts=false inngest-cli@latest dev -u http://127.0.0.1:8000/api/inngest --no-discovery
    a) npx inngest-cli@latest dev: Runs a dev server for us
    b) http://127.0.0.1:8000: Tell the dev server that I wanna connect application on that URL
7) Now you spin up a local vector DB called qdrant. qdrant_storage will be volume effectively where we store vector DB to be used in application. 
8) docker run -d --name qdrantRagDb -p 6333:6333 -v "$(pwd)/qdrant_storage:/qdrant/storage" qdrant/qdrant: This command will allow us to run qdrant locally on our computer.
    a) --name qdrantRagDb: Name of the container
    b) 6333: port to run this
    c) -v "$(pwd)/qdrant_storage:/qdrant/storage" : volume to attach 
    d) qdrant/qdrant: image to run this container from.
    e) need to have docker desktop running in background
    f) basically you're running qdrant image which is blueprint of vector db locally in docker      container and the contents are stored in the volume.
9) Now we have qdrant running locally and we're able to connect it through our code and search the database.



