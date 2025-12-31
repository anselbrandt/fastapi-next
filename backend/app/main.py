from fastapi import FastAPI
from dotenv import load_dotenv
import logfire

load_dotenv()

app = FastAPI()

logfire.configure(service_name="backend")
logfire.instrument_fastapi(app)
logfire.instrument_httpx()


@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
