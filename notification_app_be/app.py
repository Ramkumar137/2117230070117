from fastapi import FastAPI

app = FastAPI()

@app.get('/notifications')
def get_notifications():
    return {"Message: Notification Placeholder"}