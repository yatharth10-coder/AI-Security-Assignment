"""Fetch sample student scores through HTTP and visualize student averages."""
import json
from pathlib import Path
from statistics import mean
from http.server import HTTPServer, BaseHTTPRequestHandler
from threading import Thread
import requests
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
STUDENTS = [
    {"name": "Aarav", "scores": [85, 90, 80]},
    {"name": "Priya", "scores": [92, 88, 96]},
    {"name": "Rahul", "scores": [75, 80, 70]},
    {"name": "Sneha", "scores": [95, 90, 91]},
    {"name": "Rohan", "scores": [78, 82, 80]},
    {"name": "Ananya", "scores": [88, 85, 91]},
]


class StudentAPI(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/students":
            self.send_error(404)
            return
        data = json.dumps(STUDENTS).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def fetch_students(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def process_scores(students):
    if not students:
        raise ValueError("No student records received.")
    names, averages = [], []
    for student in students:
        names.append(student["name"])
        averages.append(mean(student["scores"]))
    overall = mean(score for student in students for score in student["scores"])
    return names, averages, overall


def visualize_scores(names, averages, overall, output=BASE / "student_scores.png"):
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(names, averages, color="#306C91", edgecolor="#22435C")
    ax.axhline(overall, color="#B84D42", linestyle="--",
               label=f"Overall average: {overall:.2f}")
    ax.bar_label(bars, labels=[f"{score:.2f}" for score in averages], padding=3)
    ax.set(title="Student Test Score Analysis", xlabel="Student",
           ylabel="Average score (out of 100)", ylim=(0, 105))
    ax.legend(loc="lower right")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)
    fig.tight_layout()
    fig.savefig(output, dpi=200)
    plt.close(fig)


def main():
    server = HTTPServer(("127.0.0.1", 0), StudentAPI)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/students"
        names, averages, overall = process_scores(fetch_students(url))
        print("STUDENT SCORE ANALYSIS")
        print("=" * 40)
        for name, average in zip(names, averages):
            print(f"{name}: {average:.2f}")
        print(f"Overall Average: {overall:.2f}")
        visualize_scores(names, averages, overall)
        print("Chart saved as student_scores.png")
        return 0
    except (requests.RequestException, ValueError, KeyError) as error:
        print(f"Error: {error}")
        return 1
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    raise SystemExit(main())
