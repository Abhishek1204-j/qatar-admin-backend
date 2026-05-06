"""Opportunity CRUD API routes."""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.utils.validators import validate_opportunity
from app.services.opportunity_service import (
    create_opportunity,
    get_all_opportunities,
    get_opportunity,
    update_opportunity,
    delete_opportunity,
)

opportunities_bp = Blueprint("opportunities", __name__, url_prefix="/api")


@opportunities_bp.route("/opportunities", methods=["POST"])
@jwt_required()
def create():
    admin_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}

    ok, err = validate_opportunity(data)
    if not ok:
        return jsonify({"error": err}), 400

    opp = create_opportunity(admin_id, data)
    return jsonify({"message": "Opportunity created", "opportunity": opp.to_dict()}), 201


@opportunities_bp.route("/opportunities", methods=["GET"])
@jwt_required()
def list_all():
    admin_id = int(get_jwt_identity())
    opps = get_all_opportunities(admin_id)
    return jsonify({"opportunities": [o.to_dict() for o in opps]}), 200


@opportunities_bp.route("/opportunities/<int:opp_id>", methods=["GET"])
@jwt_required()
def get_one(opp_id):
    admin_id = int(get_jwt_identity())
    try:
        opp = get_opportunity(opp_id, admin_id)
    except ValueError:
        return jsonify({"error": "Opportunity not found"}), 404
    return jsonify({"opportunity": opp.to_dict()}), 200


@opportunities_bp.route("/opportunities/<int:opp_id>", methods=["PUT"])
@jwt_required()
def update(opp_id):
    admin_id = int(get_jwt_identity())
    data = request.get_json(silent=True) or {}

    ok, err = validate_opportunity(data)
    if not ok:
        return jsonify({"error": err}), 400

    try:
        opp = update_opportunity(opp_id, admin_id, data)
    except ValueError:
        return jsonify({"error": "Opportunity not found"}), 404

    return jsonify({"message": "Opportunity updated", "opportunity": opp.to_dict()}), 200


@opportunities_bp.route("/opportunities/<int:opp_id>", methods=["DELETE"])
@jwt_required()
def delete(opp_id):
    admin_id = int(get_jwt_identity())
    try:
        delete_opportunity(opp_id, admin_id)
    except ValueError:
        return jsonify({"error": "Opportunity not found"}), 404

    return jsonify({"message": "Opportunity deleted successfully"}), 200
