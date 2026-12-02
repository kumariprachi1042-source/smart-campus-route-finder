from flask import Flask, render_template, request
from campus_graph import CAMPUS_GRAPH, LOCATIONS, dijkstra

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    route = None
    distance = None
    error = None
    source = request.form.get("source", "")
    destination = request.form.get("destination", "")

    if request.method == "POST":
        if source == destination:
            error = "Please choose two different locations."
        elif source not in LOCATIONS or destination not in LOCATIONS:
            error = "Please choose valid campus locations."
        else:
            distance, path = dijkstra(CAMPUS_GRAPH, source, destination)
            if path is None:
                error = "No route is available between these locations."
            else:
                route = path

    return render_template(
        "index.html",
        locations=LOCATIONS,
        route=route,
        distance=distance,
        error=error,
        source=source,
        destination=destination,
    )

if __name__ == "__main__":
    # Run locally at http://127.0.0.1:5000
    app.run(debug=True)
