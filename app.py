from flask import Flask, render_template, request

app = Flask(__name__)


def convert_length(value, from_unit, to_unit):
    to_meter = {
        "mm": 0.001,
        "cm": 0.01,
        "m": 1,
        "km": 1000,
        "inch": 0.0254,
        "ft": 0.3048,
    }
    meter_value = value * to_meter[from_unit]
    return meter_value / to_meter[to_unit]


def convert_weight(value, from_unit, to_unit):
    to_kg = {
        "g": 0.001,
        "kg": 1,
        "lb": 0.45359237,
        "oz": 0.028349523125,
    }
    kg_value = value * to_kg[from_unit]
    return kg_value / to_kg[to_unit]


def convert_temperature(value, from_unit, to_unit):
    if from_unit == "c":
        celsius = value
    elif from_unit == "f":
        celsius = (value - 32) * 5 / 9
    elif from_unit == "k":
        celsius = value - 273.15
    else:
        raise ValueError("Unsupported temperature unit.")

    if to_unit == "c":
        return celsius
    elif to_unit == "f":
        return (celsius * 9 / 5) + 32
    elif to_unit == "k":
        return celsius + 273.15

    raise ValueError("Unsupported temperature unit.")


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    category = "length"
    value = ""
    from_unit = "m"
    to_unit = "cm"

    if request.method == "POST":
        category = request.form.get("category", "length")
        value = request.form.get("value", "")
        from_unit = request.form.get("from_unit", "")
        to_unit = request.form.get("to_unit", "")

        try:
            number = float(value)

            if category == "length":
                result = convert_length(number, from_unit, to_unit)
            elif category == "weight":
                result = convert_weight(number, from_unit, to_unit)
            elif category == "temperature":
                result = convert_temperature(number, from_unit, to_unit)
            else:
                raise ValueError("Unsupported category.")

            result = f"{result:,.6f}".rstrip("0").rstrip(".")
        except ValueError:
            error = "올바른 숫자를 입력하고 단위를 확인해주세요."
        except KeyError:
            error = "지원하지 않는 단위입니다."
        except Exception:
            error = "변환 중 오류가 발생했습니다."

    return render_template(
        "index.html",
        result=result,
        error=error,
        category=category,
        value=value,
        from_unit=from_unit,
        to_unit=to_unit,
    )


if __name__ == "__main__":
    app.run(debug=True)
