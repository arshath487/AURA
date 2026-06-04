from fastapi import APIRouter

from logs.collector import read_logs
from llm.analyzer import analyze_logs

router = APIRouter()


@router.get("/analyze")
def analyze():

    logs = read_logs()

    result = analyze_logs(logs)

    return result