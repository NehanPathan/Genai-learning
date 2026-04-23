from fastapi import FastAPI
from fastapi.params import Query
from .client.rq_client import queue
from .queues.worker import process_query


app = FastAPI()


@app.get("/")
def root():
    return {"message": "RAG Queue Server is up and running!"}


@app.post("/chat")
def chat(query: str = Query(..., description="The user query to process")):

    job = queue.enqueue(process_query, query)

    return {"job_id": job.id, "status": "queued"}


@app.get("/job_status")
def get_results(
    job_id: str = Query(..., description="The job ID to fetch results for")
):

    job = queue.fetch_job(job_id)
    result = job.result if job.is_finished else None
    return {"job_id": job_id, "status": job.get_status(), "result": result}
