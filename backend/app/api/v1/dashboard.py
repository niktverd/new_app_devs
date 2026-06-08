from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any
from app.services.cache import get_revenue_summary
from app.core.auth import authenticate_request as get_current_user

router = APIRouter()

@router.get("/dashboard/summary")
async def get_dashboard_summary(
    property_id: str,
    current_user: dict = Depends(get_current_user)
) -> Dict[str, Any]:
    
    tenant_id = getattr(current_user, "tenant_id", "default_tenant") or "default_tenant"
    
    revenue_data = await get_revenue_summary(property_id, tenant_id)
    
    # FIX: Keep as string to preserve decimal precision (avoid float rounding errors)
    # Database stores NUMERIC(10,3) so we need exact precision for financial data
    
    return {
        "property_id": revenue_data['property_id'],
        "total_revenue": revenue_data['total'],  # Keep as string from database
        "currency": revenue_data['currency'],
        "reservations_count": revenue_data['count']
    }
