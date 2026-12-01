from fastapi import APIRouter

router = APIRouter(
	prefix="/book",
	tags=["users"]
)

@router.get("/")
def root():
	pass