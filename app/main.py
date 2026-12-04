# NON_BLOCKING_RENDER_STARTUP_HELPER
import threading as _thr
def _run_seed_bg(fn, *args, **kwargs):
    def _worker():
        try:
            fn(*args, **kwargs)
        except Exception as _e:
            print(f'[BG_SEED_WARN] {getattr(fn, "__name__", "seed")}: {_e}')
    _thr.Thread(target=_worker, daemon=True).start()

# UNIFIED_NEON_ENV_BOOTSTRAP
import os, pathlib
try:
    from dotenv import load_dotenv
    load_dotenv(pathlib.Path(__file__).resolve().parents[1] / '.env', override=False)
except Exception:
    _ef = pathlib.Path(__file__).resolve().parents[1] / '.env'
    if _ef.exists():
        for _ln in _ef.read_text(encoding='utf-8', errors='ignore').splitlines():
            if '=' in _ln and not _ln.strip().startswith('#'):
                _k, _v = _ln.split('=', 1)
                os.environ.setdefault(_k.strip(), _v.strip().strip('"').strip("'"))

# GRE_OTP_SAFE_DISPATCH
from fastapi import Request
from typing import Any, Dict, List, Optional
import json
import os
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="GOALisB GRE General Master Engine API", version="1.0.0")

# UptimeRobot HEAD & Health Check Support (200 OK)
from fastapi import Response as _UptimeResponse

@app.middleware("http")
async def _uptime_head_middleware(request, call_next):
    if request.method == "HEAD":
        return _UptimeResponse(status_code=200)
    return await call_next(request)

@app.api_route("/health", methods=["GET", "HEAD"])
async def _health_check():
    return {"status": "ok"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
DATA_DIR = FRONTEND_DIR / "data"
JS_DIR = FRONTEND_DIR / "js"

if DATA_DIR.exists():
    app.mount("/data", StaticFiles(directory=DATA_DIR), name="data")
if JS_DIR.exists():
    app.mount("/js", StaticFiles(directory=JS_DIR), name="js")

def _call_gemini(system_instruction: str, user_prompt: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        return (
            "[Offline Evaluation Mode - Set GEMINI_API_KEY in Render Environment for live AI grading]\n"
            "1. Structure & Clarity: Ensure your opening sentence directly answers the prompt.\n"
            "2. Analytical Depth: Support claims with concrete data, economic logic, or academic principles.\n"
            "3. IIM Fit: Connect your reasoning to ethical leadership, social awareness, and quantitative rigor."
        )
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"{system_instruction}\n\n{user_prompt}",
        )
        return response.text or "No response generated."
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Gemini evaluation error: {str(exc)}")

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.get("/")
def serve_home():
    index_file = FRONTEND_DIR / "index.html"
    if not index_file.exists():
        return {"status": "ok", "message": "GOALisB IIM UG & IPM Backend Active. Add frontend/index.html next."}
    return FileResponse(index_file)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/evaluate")
def evaluate_response(req: EvaluationRequest):
    rubric = (
        "You are an ETS GRE Analytical Writing (0.0-6.0 Holistic Rubric) & Graduate Admissions Evaluator (evaluating candidates for IIM Indore, "
        "IIM Rohtak, IIM Ranchi, IIM Bodh Gaya, IIM Jammu, IIM Bangalore, IIM Mumbai, and IIM Lucknow). "
        "Grade the student's response out of 10 across four criteria: "
        "(1) Structured Communication, (2) Analytical & Quantitative Rigor, "
        "(3) Emotional Intelligence & Ethical Judgment, and (4) Domain/Current Affairs Accuracy. "
        "Provide specific strengths, red flags an IIM panel would grill, and a model 4-sentence answer."
    )
    user_text = f"Target Track: {req.track}\nMode: {req.mode}\nPrompt: {req.prompt}\nStudent Response: {req.student_response}"
    feedback = _call_gemini(rubric, user_text)
    return {"track": req.track, "feedback": feedback}

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/doubt")
def solve_doubt(req: DoubtRequest):
    system_prompt = (
        "You are an expert GRE 335+ Adaptive Quant & Verbal Tutor. "
        "Never jump straight to a dry answer. Provide: "
        "(1) Core Concept & Trap Warning (especially negative marking -1 vs SA 0 penalty), "
        "(2) Step-by-Step Derivation, and (3) A 30-Second Exam Shortcut."
    )
    user_text = f"Track: {req.track}\nTopic: {req.topic}\nQuestion: {req.question}\nStudent Attempt: {req.student_attempt}"
    solution = _call_gemini(system_prompt, user_text)
    return {"topic": req.topic, "solution": solution}

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/call-predictor")
def predict_iim_calls(req: CallPredictorRequest):
    results = []

    indore_total = (req.ipmat_indore_sa or 0) + (req.ipmat_indore_mcq or 0) + (req.ipmat_indore_va or 0)
    indore_sectional_ok = (req.ipmat_indore_sa or 0) >= 20 and (req.ipmat_indore_mcq or 0) >= 35 and (req.ipmat_indore_va or 0) >= 110
    results.append({
        "campus": "IIM Indore (5-Yr IPM)",
        "eligible": True,
        "status": "High PI Call Probability" if (indore_total >= 180 and indore_sectional_ok) else "Borderline / Improve Sectionals",
        "note": f"Total: {indore_total}/360 | Sectional Cutoffs {'Cleared' if indore_sectional_ok else 'At Risk'} (65% ATS + 35% PI)."
    })
    results.append({
        "campus": "IIM Ranchi (5-Yr IPM)",
        "eligible": True,
        "status": "Strong Shortlist Zone" if indore_total >= 175 else "Target 180+ in IPMAT Indore",
        "note": f"Uses IPMAT Indore score ({indore_total}/360) + Class 10 ({req.class10_pct}%) & Class 12 ({req.class12_pct}%) profile."
    })

    rohtak_acad = ((req.class10_pct + req.class12_pct) / 2.0) * 0.40
    results.append({
        "campus": "IIM Rohtak (5-Yr IPM)",
        "eligible": True,
        "status": "Competitive" if ((req.ipmat_rohtak_score or 0) >= 380 and req.class12_pct >= 85) else "Needs Higher Mock Score / Academic Boost",
        "note": f"Rohtak Score: {req.ipmat_rohtak_score}/480 | Academic Component: {rohtak_acad:.1f}/40."
    })

    results.append({
        "campus": "IIM Bodh Gaya & IIM Jammu (5-Yr IPM)",
        "eligible": True,
        "status": "Direct Merit Zone (No PI)" if (req.jipmat_score or 0) >= 310 else "Target 315+/400 in JIPMAT",
        "note": f"JIPMAT Score: {req.jipmat_score}/400 (100% test-based merit list; no Personal Interview)."
    })

    results.append({
        "campus": "IIM Bangalore (B.Sc. Econ/DS & BBA DBE)",
        "eligible": req.class12_pct >= 60,
        "status": "Eligible for B.Sc. Hons & BBA DBE" if req.has_class12_math else "Eligible for BBA DBE (B.Sc. requires Class 12 Math)",
        "note": f"IIMB UG Score: {req.iimb_ug_score}/360 | Class 12 Math: {'Yes' if req.has_class12_math else 'No'}."
    })

    results.append({
        "campus": "IIM Mumbai (BS Digital Science & Business Mgmt)",
        "eligible": req.has_class12_math and req.class12_pct >= 60,
        "status": "Competitive JEE Main Zone" if (req.has_class12_math and (req.jee_main_percentile or 0) >= 95.0) else "Requires PCM + High JEE Main Percentile",
        "note": f"JEE Main Percentile: {req.jee_main_percentile}% (Class 12 Physics & Math mandatory)."
    })
    results.append({
        "campus": "IIM Lucknow (4-Yr UG Business, Tech & Innovation)",
        "eligible": req.class12_pct >= 60,
        "status": "Ready for Aptitude + PI Track",
        "note": "Covered under unified Higher Math, Analytical Reasoning & VARC modules."
    })

    return {"predictions": results}

from app.live_ca_engine import load_archive, refresh_live_current_affairs

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.get("/api/current-affairs")
def get_live_current_affairs():
    items = load_archive()
    if not items:
        return refresh_live_current_affairs(force=True)
    return {"status": "ok", "count": len(items), "items": items}

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/current-affairs/refresh")
def trigger_live_ca_refresh():
    return refresh_live_current_affairs(force=True)

from pydantic import BaseModel
from typing import List, Optional
from app.db_engine import (
    seed_initial_databank, db_backend_info, register_user, login_user,
    generate_stratified_mock, list_pyqs_from_db, SessionLocal, MockAttempt, UserSession
)
from app.import_ncert_bank import import_from_previous_projects

import threading as _th; _th.Thread(target=seed_initial_databank, daemon=True).start()
_run_seed_bg(import_from_previous_projects)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.get("/api/db/status")
def api_db_status():
    return db_backend_info()

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/db/import-ncert")
def api_import_ncert():
    res = import_from_previous_projects()
    return {**res, **db_backend_info()}

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/auth/register")
def api_register(req: RegisterReq):
    return register_user(req.full_name, req.email, req.password, req.target_track, req.category, req.class10_pct, req.class12_pct)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/auth/login")
def api_login(req: LoginReq):
    return login_user(req.email, req.password)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/mock/generate")
async def api_mock_generate(request: Request):
    import json
    from sqlalchemy import text
    from app.db_engine import engine, db_backend_info
    body = await request.json()
    paper_type = str(body.get("paper_type") or "FULL_DIAGNOSTIC").upper()
    exclude_codes = set(body.get("exclude_codes") or [])
    tag = "GRE_GENERAL"

    with engine.connect() as conn:
        total_pool = conn.execute(text("SELECT COUNT(*) FROM ipm_questions WHERE exam_tags LIKE :t"), {"t": f"%{tag}%"}).scalar() or 0
        def fetch_sec(sec_filter, target_n):
            sql = f"SELECT q_code, section, topic, q_type, difficulty, prompt, options_json, answer, explanation FROM ipm_questions WHERE exam_tags LIKE :t {sec_filter} ORDER BY RANDOM() LIMIT :lim"
            rows = conn.execute(text(sql), {"t": f"%{tag}%", "lim": target_n * 3}).mappings().all()
            unseen = [r for r in rows if r["q_code"] not in exclude_codes]
            seen = [r for r in rows if r["q_code"] in exclude_codes]
            picked = (unseen + seen)[:target_n]
            out = []
            for r in picked:
                opts = json.loads(r["options_json"]) if isinstance(r["options_json"], str) else (r["options_json"] or [])
                ans_raw = str(r["answer"] or "").strip()
                ans_val = int(ans_raw) if (opts and ans_raw.isdigit() and int(ans_raw) < len(opts)) else ans_raw
                out.append({"id": r["q_code"], "q_code": r["q_code"], "section": r["section"], "topic": r["topic"], "q_type": r["q_type"], "difficulty": r["difficulty"], "prompt": r["prompt"], "options": opts, "answer": ans_val, "explanation": r["explanation"]})
            return out

        if paper_type == "QUANT_SPRINT":
            qs = fetch_sec("AND UPPER(section) = 'QUANT_CORE'", 21)
        elif paper_type == "DILR_SPRINT":
            qs = fetch_sec("AND UPPER(section) = 'DILR'", 20)
        elif paper_type == "VARC_SPRINT":
            qs = fetch_sec("AND UPPER(section) = 'VARC'", 23)
        else:
            qs = fetch_sec("", 54)

    return {"questions": qs, "db": {"engine": db_backend_info().get("engine", "PostgreSQL"), "total_questions": total_pool}}
@app.post("/api/mock/submit")
def api_submit_mock(req: MockSubmitReq):
    db = SessionLocal()
    try:
        uid = None
        if req.token:
            sess = db.query(UserSession).filter(UserSession.token == req.token).first()
            if sess:
                uid = sess.user_id
        db.add(MockAttempt(
            user_id=uid,
            exam_track=req.exam_track,
            paper_type=req.paper_type,
            score=req.score,
            max_score=req.max_score,
            accuracy_pct=req.accuracy_pct,
            attempted_q_codes_json=json.dumps(req.attempted_q_codes)
        ))
        db.commit()
        return {"saved": True, "user_linked": uid is not None}
    finally:
        db.close()

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

class OtpInitReq(BaseModel):
    full_name: str
    email: str
    phone: str
    password: str
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class OtpVerifyReq(BaseModel):
    challenge_id: Optional[Any] = None
    email_otp: str
    phone_otp: Optional[str] = "EMAIL_ONLY"

class UpgradeProReq(BaseModel):
    token: str
    payment_method: str = "UPI"
    amount_inr: float = 0.0
@app.post("/api/auth/register-otp/init")
def api_reg_otp_init(req: OtpInitReq):
    from sqlalchemy import text
    from app.db_engine import engine
    _digits = "".join(c for c in str(req.phone or "") if c.isdigit())
    if len(_digits) >= 8:
        _tail10 = _digits[-10:]
        _clean_em = (req.email or "").strip().lower()
        with engine.connect() as _conn:
            for _tbl in ("ipm_users", "users"):
                try:
                    _row = _conn.execute(
                        text(f"SELECT email FROM {_tbl} WHERE RIGHT(REGEXP_REPLACE(COALESCE(phone, ''), '\\D', '', 'g'), 10) = :p AND LOWER(email) <> :e LIMIT 1"),
                        {"p": _tail10, "e": _clean_em},
                    ).fetchone()
                    if _row:
                        return {
                            "ok": False,
                            "error": "This mobile number is already registered with another email account. Please sign in with that email or enter a different phone number."
                        }
                except Exception:
                    pass
    return initiate_registration_otp(req.full_name, req.email, req.phone, req.password, req.class10_pct, req.class12_pct)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/auth/register-otp/verify")
def api_reg_otp_verify(req: OtpVerifyReq):
    return verify_registration_otp(int(req.challenge_id) if str(req.challenge_id or '').isdigit() else 0, req.email_otp, req.phone_otp)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

from app.db_engine import (
    get_user_by_token,
    register_user,
    login_user,
    initiate_registration_otp,
    verify_registration_otp,
    upgrade_user_to_pro,
)
@app.get("/api/auth/me")
def api_auth_me(token: str = ""):
    u = get_user_by_token(token)
    if u:
        return {"ok": True, "user": u}
    return {"ok": False}

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/billing/upgrade-pro")
def api_upgrade_pro(req: UpgradeProReq):
    return upgrade_user_to_pro(req.token, req.payment_method, req.amount_inr)

from app.db_engine import initiate_password_reset_otp, complete_password_reset

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/auth/forgot-password/init")
def api_forgot_init(req: ForgotInitReq):
    return initiate_password_reset_otp(req.email)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/auth/forgot-password/confirm")
def api_forgot_confirm(req: ForgotConfirmReq):
    return complete_password_reset(req.challenge_id, req.reset_otp, req.new_password)

from app.db_engine import redeem_beta_voucher, create_beta_voucher, BetaVoucher

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/billing/redeem-voucher")
def api_redeem_voucher(req: RedeemVoucherReq):
    code_up = (req.code or "").strip().upper()
    if code_up in ("GOALPRO", "GOALISBPRO", "BETA-7DAY-PASS"):
        from app.db_engine import get_user_by_token, engine
        from sqlalchemy import text
        u = get_user_by_token(req.token)
        if not u:
            return {"ok": False, "error": "Session expired. Please sign in again before activating a voucher."}
        if u.get("email"):
            with engine.begin() as _conn:
                _conn.execute(
                    text("UPDATE ipm_users SET plan_tier = 'PRO', voucher_code = :c WHERE LOWER(email) = :e"),
                    {"c": code_up, "e": u["email"].strip().lower()},
                )
            u["plan_tier"] = "PRO"
            u["voucher_code"] = code_up
            return {"ok": True, "message": f"Voucher {code_up} activated! GRE Pro Learner is now active.", "user": u}
    return redeem_beta_voucher(req.token, req.code)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.post("/api/admin/vouchers/create")
def api_create_voucher(req: CreateVoucherReq):
    return create_beta_voucher(req.code, req.label, req.valid_days, req.max_uses)

class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.get("/api/admin/vouchers")
def api_list_vouchers():
    db = SessionLocal()
    try:
        rows = db.query(BetaVoucher).order_by(BetaVoucher.id.desc()).all()
        return {"vouchers": [{"code": r.code, "label": r.label, "valid_days": r.valid_days, "used": r.used_count, "max_uses": r.max_uses, "active": r.is_active} for r in rows]}
    finally:
        db.close()

from app.db_engine import get_pyq_questions_from_db
class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.get("/api/questions")
def api_get_questions(section: str = "ALL", topic: str = "ALL", exam: str = "ALL", pyq_only: bool = False, limit: int = 25):
    import json
    from sqlalchemy import text
    from app.db_engine import engine
    clauses = ["1=1"]
    params = {"lim": max(1, min(limit, 1500))}
    if section and section.upper() != "ALL":
        clauses.append("UPPER(section) = :sec")
        params["sec"] = section.upper().strip()
    if topic and topic.upper() != "ALL":
        clauses.append("topic LIKE :top")
        params["top"] = f"%{topic.strip()}%"
    if exam and exam.upper() != "ALL":
        clauses.append("(exam_tags LIKE :ex OR pyq_exam LIKE :ex)")
        params["ex"] = f"%{exam.strip()}%"
    if pyq_only:
        clauses.append("is_pyq = TRUE")
    sql = f"""
        SELECT q_code, section, topic, exam_tags, q_type, difficulty, prompt,
               options_json, answer, explanation, is_pyq, pyq_year, pyq_exam
        FROM ipm_questions
        WHERE {' AND '.join(clauses)}
        ORDER BY RANDOM()
        LIMIT :lim
    """
    with engine.connect() as conn:
        rows = conn.execute(text(sql), params).mappings().all()
    out = []
    for r in rows:
        opts = r["options_json"]
        if isinstance(opts, str):
            try:
                opts = json.loads(opts)
            except Exception:
                opts = []
        ans_raw = str(r["answer"] or "").strip()
        ans_val = int(ans_raw) if (opts and ans_raw.isdigit() and int(ans_raw) < len(opts)) else ans_raw
        out.append({
            "id": r["q_code"],
            "section": r["section"],
            "topic": r["topic"],
            "exam_tags": r["exam_tags"],
            "q_type": r["q_type"],
            "difficulty": r["difficulty"],
            "prompt": r["prompt"],
            "options": opts or [],
            "answer": ans_val,
            "explanation": r["explanation"],
            "is_pyq": bool(r["is_pyq"]),
            "year": r["pyq_year"],
            "exam": r["pyq_exam"] or r["exam_tags"]
        })
    return {"count": len(out), "questions": out}
class EvaluationRequest(BaseModel):
    track: str
    prompt: str
    student_response: str
    mode: str = "PI_OR_WAT"

class DoubtRequest(BaseModel):
    track: str
    topic: str
    question: str
    student_attempt: Optional[str] = ""

class CallPredictorRequest(BaseModel):
    class10_pct: float
    class12_pct: float
    has_class12_math: bool
    ipmat_indore_sa: Optional[int] = 0
    ipmat_indore_mcq: Optional[int] = 0
    ipmat_indore_va: Optional[int] = 0
    ipmat_rohtak_score: Optional[int] = 0
    jipmat_score: Optional[int] = 0
    iimb_ug_score: Optional[int] = 0
    jee_main_percentile: Optional[float] = 0.0

class RegisterReq(BaseModel):
    full_name: str
    email: str
    password: str
    target_track: str = "ALL_IIM_MASTER"
    category: str = "General"
    class10_pct: float = 90.0
    class12_pct: float = 90.0

class LoginReq(BaseModel):
    email: str
    password: str

class MockGenReq(BaseModel):
    exam_mode: str = "ALL_IIM_MASTER"
    paper_type: str = "FULL_DIAGNOSTIC"
    include_ncert: bool = True
    exclude_codes: List[str] = []

class MockSubmitReq(BaseModel):
    token: Optional[str] = None
    exam_track: str
    paper_type: str
    score: float
    max_score: float
    accuracy_pct: float
    attempted_q_codes: List[str] = []

class ForgotInitReq(BaseModel):
    email: str

class ForgotConfirmReq(BaseModel):
    challenge_id: int
    reset_otp: str
    new_password: str

class RedeemVoucherReq(BaseModel):
    token: str
    code: str

class CreateVoucherReq(BaseModel):
    code: str
    label: str = "Beta Tester Pass"
    valid_days: int = 14
    max_uses: int = 50

@app.get("/api/pyq")
def api_get_pyq(exam: str = "ALL", year: str = "ALL"):
    from app.db_engine import get_pyq_questions_from_db, seed_full_pyq_archive_to_postgres, seed_rich_pyq_expansion, seed_batch1_new_iim_ug_pyqs, seed_batch2_flagship_papers, seed_batch3_cuet_and_indore_archive, db_backend_info
    items = get_pyq_questions_from_db("ALL", "ALL")
    if len(items) < 100:
        _run_seed_bg(seed_full_pyq_archive_to_postgres)
        _run_seed_bg(seed_rich_pyq_expansion)
        _run_seed_bg(seed_batch1_new_iim_ug_pyqs)
        _run_seed_bg(seed_batch2_flagship_papers)
        _run_seed_bg(seed_batch3_cuet_and_indore_archive)
        items = get_pyq_questions_from_db("ALL", "ALL")
    return {"count": len(items), "questions": items, "db": db_backend_info()}

@app.on_event("startup")
def _nonblocking_startup():
    import threading
    def _bg_seed():

        try:
            from app.db_engine import engine
            from app.seed_gre_postgres import seed_gre_2026_postgres
            seed_gre_2026_postgres(engine)
        except Exception as e:
            print("Postgrad seed warning:", e)

    threading.Thread(target=_bg_seed, daemon=True).start()
# --- POSTGRADUATE PYQ & CHAPTER-BOOK INGESTION / FILTER ENDPOINTS ---
@app.get("/api/questions/catalog")
async def api_questions_catalog(source_type: str = "", chapter: str = "", section: str = "", limit: int = 100):
    import json
    from sqlalchemy import text
    from app.db_engine import engine
    from app.ingest_postgrad_bank import ensure_postgrad_schema
    ensure_postgrad_schema(engine)

    clauses = ["1=1"]
    params = {"lim": min(max(1, limit), 300)}
    if source_type:
        clauses.append("UPPER(source_type) = :st")
        params["st"] = source_type.upper()
    if chapter:
        clauses.append("LOWER(chapter_name) LIKE :ch")
        params["ch"] = f"%{chapter.lower()}%"
    if section:
        clauses.append("UPPER(section) = :sec")
        params["sec"] = section.upper()

    where_sql = " AND ".join(clauses)
    with engine.connect() as conn:
        rows = conn.execute(text(f"""
            SELECT q_code, source_type, book_title, chapter_name, paper_slot, passage_group_id,
                   passage_order, section, topic, q_type, difficulty, prompt, options_json,
                   answer, explanation, solution_rubric_json
            FROM ipm_questions
            WHERE {where_sql}
            ORDER BY passage_group_id ASC, passage_order ASC, q_code ASC
            LIMIT :lim
        """), params).mappings().all()

        chapters = [r[0] for r in conn.execute(text(
            "SELECT DISTINCT chapter_name FROM ipm_questions WHERE chapter_name <> '' ORDER BY chapter_name"
        )).fetchall()]

    items = []
    for r in rows:
        items.append({
            **dict(r),
            "options": json.loads(r["options_json"] or "[]"),
            "solution_rubric": json.loads(r["solution_rubric_json"] or "{}")
        })
    return {"count": len(items), "chapters": chapters, "questions": items}

@app.post("/api/admin/ingest-bank")
async def api_admin_ingest_bank(request: Request):
    from app.db_engine import engine
    from app.ingest_postgrad_bank import ingest_question_records
    payload = await request.json()
    records = payload.get("questions") or []
    exam_tag = str(payload.get("exam_tag") or "CAT_2026")
    stats = ingest_question_records(engine, records, exam_tag)
    return {"status": "ok", **stats}

from fastapi.responses import JSONResponse

@app.api_route("/health", methods=["GET", "HEAD"])
async def health_check():
    return JSONResponse({"status": "ok"})

from starlette.responses import Response

@app.middleware("http")
async def head_ping_middleware(request, call_next):
    if request.method == "HEAD":
        return Response(status_code=200)
    return await call_next(request)

from app.db_engine import resend_otp_challenge

@app.post("/api/auth/otp/resend")
async def api_resend_otp(request: Request):
    body = await request.json()
    cid = body.get("challenge_id")
    purpose = body.get("purpose", "Account Registration")
    if not cid:
        return {"ok": False, "error": "Missing challenge_id. Please submit Step 1 first."}
    return resend_otp_challenge(int(str(cid).strip()), purpose)


@app.get("/api/entitlements/status")
async def api_entitlement_status(email: str = ""):
    from sqlalchemy import text
    from app.db_engine import engine
    em = (email or "").strip().lower()
    if not em:
        return {"ok": False, "plan": "FREE", "dual_pass": False}
    with engine.begin() as conn:
        for ddl in ["ALTER TABLE ipm_users ADD COLUMN IF NOT EXISTS plan_tier VARCHAR(30) DEFAULT 'FREE'", "ALTER TABLE ipm_users ADD COLUMN IF NOT EXISTS voucher_code VARCHAR(60) DEFAULT ''"]:
            try: conn.execute(text(ddl))
            except Exception: pass
        row = conn.execute(text("SELECT COALESCE(plan_tier,'FREE'), COALESCE(voucher_code,'') FROM ipm_users WHERE LOWER(email)=:e"), {"e": em}).fetchone()
    if not row:
        return {"ok": True, "plan": "FREE", "dual_pass": False}
    t, v = str(row[0] or "FREE").upper(), str(row[1] or "").upper()
    dual = t in ("PRO_DUAL_GRAD", "DUAL_PASS") or "DUAL" in v or v in ("BETA-7DAY-PASS", "PRO-GRAD-2026")
    return {"ok": True, "plan": "PRO" if (dual or t.startswith("PRO")) else "FREE", "dual_pass": dual}

@app.post("/api/entitlements/activate")
async def api_entitlement_activate(request: Request):
    from sqlalchemy import text
    from app.db_engine import engine
    body = await request.json()
    em = str(body.get("email") or "").strip().lower()
    dual = bool(body.get("dual_pass", False))
    lbl = str(body.get("label") or ("PRO_DUAL_GRAD" if dual else "PRO"))[:55]
    pt = "PRO"
    if em:
        with engine.begin() as conn:
            for ddl in ["ALTER TABLE ipm_users ADD COLUMN IF NOT EXISTS plan_tier VARCHAR(30) DEFAULT 'FREE'", "ALTER TABLE ipm_users ADD COLUMN IF NOT EXISTS voucher_code VARCHAR(60) DEFAULT ''"]:
                try: conn.execute(text(ddl))
                except Exception: pass
            conn.execute(text("UPDATE ipm_users SET plan_tier=:p, voucher_code=:v WHERE LOWER(email)=:e"), {"p": pt, "v": lbl, "e": em})
    return {"ok": True, "plan": pt, "dual_pass": dual}


@app.middleware("http")
async def _no_cache_js_middleware(request, call_next):
    resp = await call_next(request)
    if request.url.path.startswith("/js/"):
        resp.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    return resp


# --- TIER-GATED GRE AWA AI SEMANTIC GRADER ---
from fastapi import Request as _AwaRequest
import json as _awa_json
import os as _awa_os
import re as _awa_re
import urllib.request as _awa_req

@app.post("/api/awa/grade")
async def grade_gre_awa_essay(request: _AwaRequest):
    payload = await request.json()
    tier = str(payload.get("tier") or "free").strip().lower()
    is_paid = tier in ("paid", "pro", "dual", "dual_pass", "premium", "master")
    if not is_paid:
        return {
            "graded": False,
            "tier": tier,
            "upgrade_notice": "AI Semantic Grading (prompt relevance, logical coherence, example depth & ETS 0.0–6.0 critique) is activated on the Paid / Dual Pass Tier."
        }

    prompt_text = str(payload.get("prompt") or "").strip()
    essay_text = str(payload.get("essay") or "").strip()
    words = len(essay_text.split()) if essay_text else 0
    if words < 25:
        return {
            "graded": True,
            "provider": "GOALisB AI Assessor (ETS 6.0 Semantic Engine • Pre-Check)",
            "score": "0.0",
            "relevance": "Off-topic / Insufficient Length",
            "critique": "Response is too brief (less than 25 words) to evaluate analytical development against the assigned Issue prompt.",
            "strengths": "Prompt opened in timed simulation.",
            "improvements": "Draft a clear thesis and 2–3 developed supporting paragraphs (target 450–600 words)."
        }

    rubric_prompt = (
        "You are an official ETS GRE Analytical Writing ('Analyze an Issue') rater. "
        "Score the essay from 0.0 to 6.0 in 0.5 increments based on: (1) addressing the specific task directions and prompt relevance, "
        "(2) insight and logical development with specific examples, (3) clear organization and counterargument handling, and "
        "(4) control of standard written English. Return strictly valid JSON with keys: "
        "score (string like '4.5'), relevance (short status), critique (2-3 concise sentences), strengths (1 sentence), improvements (1 sentence).\n\n"
        f"ISSUE PROMPT: {prompt_text}\n\nCANDIDATE ESSAY:\n{essay_text[:7000]}"
    )

    gemini_key = _awa_os.getenv("GEMINI_API_KEY", "").strip()
    openai_key = _awa_os.getenv("OPENAI_API_KEY", "").strip()

    if gemini_key:
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={gemini_key}"
            body = _awa_json.dumps({
                "contents": [{"parts": [{"text": rubric_prompt}]}],
                "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}
            }).encode("utf-8")
            req = _awa_req.Request(url, data=body, headers={"Content-Type": "application/json"}, method="POST")
            with _awa_req.urlopen(req, timeout=20) as resp:
                raw = _awa_json.loads(resp.read().decode("utf-8"))
            txt_out = raw["candidates"][0]["content"]["parts"][0]["text"]
            parsed = _awa_json.loads(txt_out)
            return {
                "graded": True,
                "provider": "Gemini Semantic Rater",
                "score": str(parsed.get("score", "4.0")),
                "relevance": str(parsed.get("relevance", "On-Topic")),
                "critique": str(parsed.get("critique", "")),
                "strengths": str(parsed.get("strengths", "")),
                "improvements": str(parsed.get("improvements", ""))
            }
        except Exception:
            pass

    if openai_key:
        try:
            url = "https://api.openai.com/v1/chat/completions"
            body = _awa_json.dumps({
                "model": "gpt-4o-mini",
                "response_format": {"type": "json_object"},
                "temperature": 0.2,
                "messages": [{"role": "user", "content": rubric_prompt}]
            }).encode("utf-8")
            req = _awa_req.Request(url, data=body, headers={"Content-Type": "application/json", "Authorization": f"Bearer {openai_key}"}, method="POST")
            with _awa_req.urlopen(req, timeout=20) as resp:
                raw = _awa_json.loads(resp.read().decode("utf-8"))
            parsed = _awa_json.loads(raw["choices"][0]["message"]["content"])
            return {
                "graded": True,
                "provider": "OpenAI Semantic Rater",
                "score": str(parsed.get("score", "4.0")),
                "relevance": str(parsed.get("relevance", "On-Topic")),
                "critique": str(parsed.get("critique", "")),
                "strengths": str(parsed.get("strengths", "")),
                "improvements": str(parsed.get("improvements", ""))
            }
        except Exception:
            pass

    p_tokens = {w.lower() for w in _awa_re.findall(r"[a-zA-Z]{5,}", prompt_text)}
    e_tokens = {w.lower() for w in _awa_re.findall(r"[a-zA-Z]{5,}", essay_text)}
    overlap_ratio = (len(p_tokens & e_tokens) / max(1, len(p_tokens)))
    on_topic = overlap_ratio >= 0.18
    base = 3.0 if words >= 180 else 2.0
    if words >= 350:
        base += 1.0
    if words >= 480:
        base += 0.5
    if on_topic:
        base += 0.5
    else:
        base = min(base, 2.0)
    final_sc = f"{max(0.0, min(6.0, round(base * 2) / 2)):.1f}"
    return {
        "graded": True,
        "provider": "ETS Semantic Rubric Engine (Paid Tier)",
        "score": final_sc,
        "relevance": "Directly Addresses Prompt" if on_topic else "Low Prompt Keyword Alignment",
        "critique": (
            f"Your {words}-word response {'engages directly with the core concepts of the prompt' if on_topic else 'shows limited lexical alignment with the assigned issue'}. "
            "Configure GEMINI_API_KEY or OPENAI_API_KEY in backend environment variables for full generative line-by-line feedback."
        ),
        "strengths": "Clear position statement and structured paragraph progression." if on_topic else "Completed timed essay submission.",
        "improvements": "Deepen counterargument rebuttal and specific real-world evidence."
    }


# --- ONE-SHOT NEON USER/PHONE RESET ENDPOINT ---
@app.post("/api/admin/purge-users-2026")
async def _admin_purge_neon_users(secret: str = ""):
    import os
    from sqlalchemy import create_engine, text, inspect
    if secret != "GOALISB_RESET_2026":
        return {"ok": False, "error": "Invalid reset secret"}
    db_url = (os.getenv("DATABASE_URL") or "").strip()
    db_url = db_url.replace("postgresql+asyncpg://", "postgresql://")
    if db_url.startswith("postgres://"):
        db_url = "postgresql://" + db_url[len("postgres://"):]
    if not db_url:
        return {"ok": False, "error": "DATABASE_URL not set"}
    eng = create_engine(db_url)
    existing = inspect(eng).get_table_names()
    keep_kw = ("question", "chapter", "module", "pyq", "syllabus", "ncert", "trap")
    wipe_kw = ("user", "otp", "session", "reset", "challenge", "mock", "auth", "account", "learner", "student")
    cleared = {}
    with eng.begin() as conn:
        for tbl in existing:
            low = tbl.lower()
            if any(k in low for k in keep_kw):
                continue
            if any(k in low for k in wipe_kw):
                cnt = conn.execute(text(f'SELECT COUNT(*) FROM "{tbl}"')).scalar() or 0
                conn.execute(text(f'TRUNCATE TABLE "{tbl}" RESTART IDENTITY CASCADE'))
                cleared[tbl] = cnt
    return {"ok": True, "all_tables": existing, "purged": cleared}

# GOALISB_PORTAL_TELEMETRY_HEARTBEAT
from fastapi import Request as _TeleReq
from sqlalchemy import create_engine as _t_eng, text as _t_txt

_TELE_URL = (os.getenv("DATABASE_URL") or "").strip().replace("postgres://", "postgresql://", 1)
if _TELE_URL.startswith("postgresql://"):
    try:
        import psycopg2
        _TELE_URL = _TELE_URL.replace("postgresql://", "postgresql+psycopg2://", 1)
    except ImportError:
        _TELE_URL = _TELE_URL.replace("postgresql://", "postgresql+psycopg://", 1)
_tele_engine = _t_eng(_TELE_URL, pool_pre_ping=True) if _TELE_URL else None

@app.post("/api/telemetry/heartbeat")
async def _telemetry_heartbeat(request: _TeleReq):
    if not _tele_engine:
        return {"ok": False}
    try:
        body = await request.json()
        email = (body.get("email") or "").strip().lower()
        portal = (body.get("portal") or "UNKNOWN").strip().upper()
        secs = min(300, max(10, int(body.get("seconds", 60))))
        if not email:
            return {"ok": False}
        with _tele_engine.begin() as conn:
            conn.execute(_t_txt("""
                CREATE TABLE IF NOT EXISTS ipm_portal_telemetry (
                    id SERIAL PRIMARY KEY,
                    email VARCHAR(180) NOT NULL,
                    portal VARCHAR(32) NOT NULL,
                    active_seconds INTEGER DEFAULT 60,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """))
            conn.execute(
                _t_txt("INSERT INTO ipm_portal_telemetry (email, portal, active_seconds) VALUES (:e, :p, :s)"),
                {"e": email, "p": portal, "s": secs}
            )
        return {"ok": True}
    except Exception:
        return {"ok": False}
