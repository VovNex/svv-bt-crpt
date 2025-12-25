from flask import Flask, render_template, jsonify, request

def create_app(state, symbols):
    app = Flask(__name__)
    app.config["TEMPLATES_AUTO_RELOAD"] = True

    @app.route("/")
    def index():
        return render_template("index.html", symbols=symbols)

    @app.route("/state")
    def get_state():
        symbol=request.args.get("symbol",symbols[0])
        return jsonify({
            "symbol":symbol,
            "price":state.price,
            "signal":state.signal,
            "pnl":state.pnl,
            "correlation":state.correlation,
            "ensemble":getattr(state,"ensemble",0.0),
            "last_update":state.last_update
        })

    return app
