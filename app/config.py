import tomllib

def get_config(path) -> dict:
	with open(path, "rb") as f:
		cfg = tomllib.load(f)
	return cfg