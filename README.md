# Smart Campus Route Finder

A beginner-friendly B.Tech CSE DSA project that finds the shortest walking route between two sample campus locations.

## DSA concept
- **Graph:** each campus location is a vertex and each walkway is an edge.
- **Weighted undirected graph:** edge weights are example walking distances in metres.
- **Adjacency list:** stores each location and its connected neighbours.
- **Dijkstra's algorithm:** computes the minimum-distance path using a min-heap priority queue (`heapq`).

Dijkstra is suitable because all sample edge weights are non-negative. It is not appropriate for negative edge weights.

## Technology stack
- Python 3
- Flask
- HTML and CSS
- Python `heapq` library
- No database is required for this small static demonstration; campus graph data is stored in `campus_graph.py`.

## Run locally
1. Install Python 3.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `python -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Start the app: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

## Test the algorithm
Run: `python -m unittest discover -s tests -v`

## Sample data warning
The locations and distances are fictional demonstration data, not a map of your actual college. Replace the locations and edge distances in `campus_graph.py` with verified campus information before presenting it as a real campus navigation tool.

## GitHub upload
1. Sign in at https://github.com and create a new **public** repository named `smart-campus-route-finder`.
2. Keep the repository empty when creating it (do not add README if you plan to push this folder).
3. Install Git, then open a terminal in this project folder.
4. Run these commands, replacing YOUR-USERNAME with your GitHub username:

```bash
git init
git add .
git commit -m "Initial Smart Campus Route Finder project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/smart-campus-route-finder.git
git push -u origin main
```

5. Your repository URL will be `https://github.com/YOUR-USERNAME/smart-campus-route-finder`.

Do not submit a made-up GitHub URL. First create the repository and successfully push the code, then paste its actual URL into the form.

## Individual project
Group size: 1 student (individual project). Add your own name, roll number, college name, and supervisor details to the synopsis and presentation before submission.
