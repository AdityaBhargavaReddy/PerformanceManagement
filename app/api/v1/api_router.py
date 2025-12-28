from fastapi import APIRouter

from app.api.v1.routers import auth, goal, kra, appraisal, appraisal_cycle, feedback

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(goal.router)
api_router.include_router(kra.router)
api_router.include_router(appraisal.router)
api_router.include_router(appraisal_cycle.router)
api_router.include_router(feedback.router)

