"""Opportunity service — CRUD business logic."""
from app.extensions import db
from app.models.opportunity import Opportunity


def create_opportunity(admin_id: int, data: dict) -> Opportunity:
    max_app = data.get("max_applicants")
    if max_app is not None and max_app != "":
        max_app = int(max_app)
    else:
        max_app = None

    opp = Opportunity(
        admin_id=admin_id,
        opportunity_name=data["opportunity_name"].strip(),
        duration=data["duration"].strip(),
        start_date=data["start_date"].strip(),
        description=data["description"].strip(),
        skills_to_gain=data.get("skills_to_gain", "").strip(),
        category=data["category"].strip(),
        future_opportunities=data["future_opportunities"].strip(),
        max_applicants=max_app,
    )
    db.session.add(opp)
    db.session.commit()
    return opp


def get_all_opportunities(admin_id: int) -> list[Opportunity]:
    return Opportunity.query.filter_by(admin_id=admin_id).order_by(
        Opportunity.created_at.desc()
    ).all()


def get_opportunity(opp_id: int, admin_id: int) -> Opportunity:
    opp = Opportunity.query.filter_by(id=opp_id, admin_id=admin_id).first()
    if not opp:
        raise ValueError("Opportunity not found")
    return opp


def update_opportunity(opp_id: int, admin_id: int, data: dict) -> Opportunity:
    opp = get_opportunity(opp_id, admin_id)

    opp.opportunity_name = data["opportunity_name"].strip()
    opp.duration = data["duration"].strip()
    opp.start_date = data["start_date"].strip()
    opp.description = data["description"].strip()
    opp.skills_to_gain = data.get("skills_to_gain", "").strip()
    opp.category = data["category"].strip()
    opp.future_opportunities = data["future_opportunities"].strip()

    max_app = data.get("max_applicants")
    if max_app is not None and max_app != "":
        opp.max_applicants = int(max_app)
    else:
        opp.max_applicants = None

    db.session.commit()
    return opp


def delete_opportunity(opp_id: int, admin_id: int) -> None:
    opp = get_opportunity(opp_id, admin_id)
    db.session.delete(opp)
    db.session.commit()
