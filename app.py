from app import app, environment

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=environment.port, debug=environment.debug)
