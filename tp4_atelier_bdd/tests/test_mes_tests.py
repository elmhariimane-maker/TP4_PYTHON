"""Mes tests : le bonus de l'étape 7."""
import pytest
from sqlalchemy import exc
from sqlalchemy.orm import Session

from modeles import Machine


def test_intervention_orm(depot_orm):
    depot_orm.enregistrer_intervention("M-02", "2026-10-13", "Sara", 45)
    with pytest.raises(exc.IntegrityError):
        depot_orm.enregistrer_intervention("M-04", "2026-10-14", "Youssef", 0)
    with Session(depot_orm.moteur) as session:
        assert session.get(Machine, "M-02").derniere_revision == "2026-10-13"
        assert session.get(Machine, "M-04").derniere_revision is None
