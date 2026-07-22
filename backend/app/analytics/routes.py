from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/analytics", tags=["analytics"])

@router.get("/dashboard")
def get_dashboard_analytics() -> Dict[str, Any]:
    # Mock data to feed frontend ApexCharts
    return {
        "applications": {
            "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "series": [12, 19, 32, 28, 45, 60]
        },
        "ats_average": {
            "series": [74.5] # gauge chart
        },
        "offers_vs_rejections": {
            "labels": ["Applied", "Interviews", "Offers", "Rejections"],
            "series": [60, 15, 3, 12]
        }
    }
