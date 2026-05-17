import psutil
from fastapi import APIRouter
router = APIRouter(prefix='/monitor', tags=['Monitoring'])
@router.get('/health/detailed')
async def detailed_health(): return {'status': 'healthy', 'ram_percent': psutil.virtual_memory().percent}