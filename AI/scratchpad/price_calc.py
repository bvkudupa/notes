import json
from math import cos
from pathlib import Path
price_list = []
script_dir = Path(__file__).resolve().parent
with open(script_dir / "prices.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line or line.startswith("model"):
            continue

        model, input_cost, output_cost = line.split()

        price = {
            "model": model,
            "input_cost": float(input_cost.removeprefix("$")),
            "output_cost": float(output_cost.removeprefix("$")),
        }

        price_list.append(price)

# print(json.dumps(price_list, indent=4))

for model in (price_list):
    cost = 0
    input_cost = 0
    output_cost = 0
    print(model["model"])
    # print(type(model["input_cost"]))
    # cost = prompt_tokens     / 1,000,000 * input_price
    #  + completion_tokens / 1,000,000 * output_price
    input_cost = ((20000*800/1000000) * model["input_cost"])
    output_cost = ((20000*300/1000000) * model["output_cost"])
    total_cost = input_cost + output_cost
    print(f"input_cost=${input_cost:.2f}")
    print(f"output_cost=${output_cost:.2f}")
    print(f"total_cost=${total_cost:.2f}")

    

