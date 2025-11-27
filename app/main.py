from fastapi import FastAPI
from app.routers import auth, users, posts, comments, likes, notifications

app = FastAPI(
	title="Blogging App API",
	docs_url="/docs",           # Swagger UI
	redoc_url="/redoc"          # Redoc UI
)

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(posts.router, prefix="/posts", tags=["Posts"])
app.include_router(comments.router, prefix="/comments", tags=["Comments"])
app.include_router(likes.router, prefix="/likes", tags=["Likes"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
