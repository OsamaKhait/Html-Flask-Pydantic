from flask import Flask, render_template, request, redirect, url_for, flash
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional

app = Flask(__name__)
app.secret_key = "dev-secret"  # nécessaire pour flash()

# -----------------------
# "Base de données" en mémoire avec Pydantic
# -----------------------
class Supplier(BaseModel):
    id: int
    name: str = Field(min_length=1)
    address: str
    email: EmailStr
    phone: str

# jeu de données initial pour la démo
SUPPLIERS: List[Supplier] = [
    Supplier(id=1, name="Fournisseur A", address="123 Rue de Paris, 75000 Paris", email="fournisseurA@example.com", phone="01 23 45 67 89"),
    Supplier(id=2, name="Fournisseur B", address="456 Boulevard de Lyon, 69000 Lyon", email="fournisseurB@example.com", phone="04 56 78 90 12"),
    Supplier(id=3, name="Fournisseur C", address="789 Avenue de Marseille, 13000 Marseille", email="fournisseurC@example.com", phone="09 87 65 43 21"),
    Supplier(id=4, name="Fournisseur D", address="321 Place de Nice, 06000 Nice", email="fournisseurD@example.com", phone="06 78 56 34 12"),
]


def next_id() -> int:
    return (max((s.id for s in SUPPLIERS), default=0) + 1)


# -----------------------
# Routes
# -----------------------
@app.get("/")
def home():
    return redirect(url_for("list_suppliers"))


@app.get("/suppliers")
def list_suppliers():
    return render_template("suppliers/list.html", suppliers=SUPPLIERS)


@app.get("/suppliers/new")
def new_supplier():
    # valeurs par défaut (reprennent votre form-supplier.html)
    draft = Supplier(id=0, name="ElecTout", address="6 Av de la République, 74 100 Cluses",
                     email="daniel.larieux@wanadoo.fr", phone="00 33 06 25 15 86")
    return render_template("suppliers/form.html", supplier=draft, is_edit=False)


@app.post("/suppliers")
def create_supplier():
    try:
        data = Supplier(
            id=next_id(),
            name=request.form.get("name", "").strip(),
            address=request.form.get("address", "").strip(),
            email=request.form.get("email", "").strip(),
            phone=request.form.get("phone", "").strip(),
        )
    except Exception as e:
        flash(f"Erreur de validation: {e}", "danger")
        return redirect(url_for("new_supplier"))

    SUPPLIERS.append(data)
    flash("Fournisseur ajouté avec succès", "success")
    return redirect(url_for("list_suppliers"))


@app.get("/suppliers/<int:supplier_id>/edit")
def edit_supplier(supplier_id: int):
    supplier = next((s for s in SUPPLIERS if s.id == supplier_id), None)
    if not supplier:
        flash("Fournisseur introuvable", "warning")
        return redirect(url_for("list_suppliers"))
    return render_template("suppliers/form.html", supplier=supplier, is_edit=True)


@app.post("/suppliers/<int:supplier_id>")
def update_supplier(supplier_id: int):
    supplier = next((s for s in SUPPLIERS if s.id == supplier_id), None)
    if not supplier:
        flash("Fournisseur introuvable", "warning")
        return redirect(url_for("list_suppliers"))

    try:
        updated = Supplier(
            id=supplier.id,
            name=request.form.get("name", "").strip(),
            address=request.form.get("address", "").strip(),
            email=request.form.get("email", "").strip(),
            phone=request.form.get("phone", "").strip(),
        )
    except Exception as e:
        flash(f"Erreur de validation: {e}", "danger")
        return redirect(url_for("edit_supplier", supplier_id=supplier.id))

    # appliquer la mise à jour en place
    idx = SUPPLIERS.index(supplier)
    SUPPLIERS[idx] = updated

    flash("Fournisseur modifié avec succès", "success")
    return redirect(url_for("list_suppliers"))


@app.post("/suppliers/<int:supplier_id>/delete")
def delete_supplier(supplier_id: int):
    global SUPPLIERS
    before = len(SUPPLIERS)
    SUPPLIERS = [s for s in SUPPLIERS if s.id != supplier_id]
    if len(SUPPLIERS) < before:
        flash("Fournisseur supprimé", "info")
    else:
        flash("Fournisseur introuvable", "warning")
    return redirect(url_for("list_suppliers"))


if __name__ == "__main__":
    # Flask détecte automatiquement static/ et templates/
    app.run(debug=True)