import pandas as pd
import json

# Cargar mapping
with open("config/mappings.json") as f:
    config = json.load(f)

mapeo = {v: k for k, v in config["sicar_to_odoo_productos"].items()}

# Leer Excel de SICAR
df_sicar = pd.read_excel("productos_sicar.xlsx")

# Renombrar columnas según Odoo
df_odoo = df_sicar.rename(columns=mapeo)

# Agregar valores por defecto
for col, val in config["valores_por_defecto"].items():
    df_odoo[col] = val

# Guardar Excel listo para Odoo
df_odoo.to_excel("productos_odoo.xlsx", index=False)