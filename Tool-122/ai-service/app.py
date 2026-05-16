from flask import Flask
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from routes.report import report_bp

app = Flask(__name__)

# Rate Limiter
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["30 per minute"]
)

# Register Blueprint
app.register_blueprint(report_bp)

# Health Check Route
@app.route("/health")
def health():
    return {
        "status": "healthy",
        "service": "AI Audit Service"
    }

# Run Server
if __name__ == "__main__":
    app.run(debug=True, port=5000)