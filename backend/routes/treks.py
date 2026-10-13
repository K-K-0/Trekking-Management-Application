# from service.redis import get_cache, set_cache

from flask import Blueprint, request, jsonify
from model.trek import Trek

trek_bp = Blueprint("treks", __name__)

@trek_bp.route("/", methods=["GET"])
def get_treks():
    # difficulty = request.args.get("difficulty", "")
    # location = request.args.get("location", "")
    # duration = request.args.get("duration", "")
    # search = request.args.get("search", "")


    # cache_key = f"treks:{difficulty}:{location}:{duration}:{search}"
    # cached = get_cache(cache_key)

    # if cached:
    #     return jsonify({
    #         'source': 'cache',
    #         'data': cached
    #     })


    query = Trek.query.filter(Trek.status.in_(['Approved', 'Open']))
    print(query)

    # if difficulty:
    #     query = query.filter(Trek.difficulty == difficulty)
    # if location:
    #     query = query.filter(Trek.location.ilike(f'%{location}%'))

    # if duration:
    #     query = query.filter(Trek.duration == int(duration))
    # if search:
    #     query = query.filter(Trek.name.ilike(f'%{search}%') | Trek.location.ilike(f'%{search}%'))

    treks = query.all()
    result = [trek.to_dict() for trek in treks]

    # set_cache(cache_key, result, ttl=300)

    return jsonify({"source": "db", "result":result}), 200

@trek_bp.route("/<int:trek_id>", methods=['GET'])
def get_trek(trek_id):
    
    cache_key = f"trek:{trek_id}"
    # cached = get_cache(cache_key)
    # if cached:
    #     return jsonify({
    #         'source': 'cache',
    #         'data': cached
    #     })
    trek = Trek.query.get_or_404(trek_id)
    if not trek:
        return jsonify({"error": "Trek is not available"})
    result = trek.to_dict()

    # set_cache(cache_key, result, ttl=300)

    return jsonify(result), 200