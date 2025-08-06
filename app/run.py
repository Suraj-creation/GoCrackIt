from application import create_app
from config import Config

app = create_app()

if __name__ == '__main__':
    # Validate configuration before starting
    if Config.validate_config():
        print("🚀 Starting GoCrackIT Information Extraction Platform...")
        print("📱 Application will be available at: http://127.0.0.1:5000")
        app.run(debug=True)
    else:
        print("\n❌ Application cannot start due to missing configuration.")
        print("Please fix the configuration issues and try again.")
