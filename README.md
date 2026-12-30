# iPhone Resale Price Predictor

An educational notebook that explores and compares regression models for estimating a used phone's resale price from its specifications and condition.

## Project files

- `iPhoneResalePricePredictor.ipynb` — the exploration, model comparison, and sample quotes.
- `used_phones_class.csv` — the dataset used by the notebook. The notebook describes this as simulated data; it is included with the owner's permission.
- `phone_validation.py` — reusable validation for prices and quote inputs.
- `tests/` — focused tests for the validation behavior.

## Run locally

Use Python 3.9 or newer:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

Open `iPhoneResalePricePredictor.ipynb` in Jupyter and run it from the project directory so it can find `used_phones_class.csv`.

## Run in Google Colab

Upload the notebook, CSV, and `phone_validation.py` into the same Colab working directory, or clone this repository into the runtime and run the notebook from the project directory. Install the packages in `requirements.txt` if they are not already available.

## Method and limitations

The notebook uses a held-out 30% test split (`random_state=42`) to compare a one-feature baseline, linear regression, a decision tree, and a random forest. Missing battery health is imputed using the training split's median. The quote range is a simple fixed-width range based on the decision tree's test-set MAE; it is not a calibrated confidence interval.

This is a teaching example, not a production pricing service. Its results depend on the included simulated dataset and should not be used as real market guidance.

## License

This project, including the included dataset, is distributed under the MIT License. See `LICENSE`.
