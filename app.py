from flask import Flask, render_template, request

app = Flask(__name__)


def parse_interests(text: str) -> set:
    if not text:
        return set()
    items = [item.strip().lower() for item in text.split(',') if item.strip()]
    return set(items)


@app.route('/', methods=['GET', 'POST'])
def index():
    p1_raw = ''
    p2_raw = ''
    results = None

    if request.method == 'POST':
        p1_raw = request.form.get('partner1', '')
        p2_raw = request.form.get('partner2', '')

        p1 = parse_interests(p1_raw)
        p2 = parse_interests(p2_raw)

        common = sorted(p1 & p2)
        unique_p1 = sorted(p1 - p2)
        unique_p2 = sorted(p2 - p1)
        union = p1 | p2

        if union:
            jaccard = len(common) / len(union)
        else:
            jaccard = 0.0

        compatibility = round(jaccard * 100.0, 2)

        if compatibility >= 80:
            message = "Perfect match made by choice 💞"
        elif compatibility >= 50:
            message = "You share wonderful vibes 💫"
        else:
            message = "Differences make you unique — explore them together 🌱"

        results = {
            'compatibility': compatibility,
            'common': common,
            'unique_p1': unique_p1,
            'unique_p2': unique_p2,
            'message': message,
        }

    return render_template('index.html',
                           p1_raw=p1_raw,
                           p2_raw=p2_raw,
                           results=results)


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
