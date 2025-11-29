from flask import Flask

app = Flask(__name__)


@app.route('/')
def home():
    return "<h1>Hello World :)</h1>"


@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"<h2>Hello {name}</h2>"


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit"""
    return celsius * 9.0 / 5 + 32


@app.route('/convert/<celsius>')
def convert_temperature(celsius):
    try:
        celsius_value = float(celsius)
    except ValueError:
        return "Invalid number."

    fahrenheit = c_to_f(celsius_value)
    return f"{celsius_value}°C = {fahrenheit:.2f}°F"


if __name__ == '__main__':
    app.run(debug=True)
