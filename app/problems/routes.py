from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import Problem, User

problems_bp = Blueprint("problems", __name__)

# Post a new problem
@problems_bp.route("/", methods=["POST"])
def post_problem():
    data = request.json
    if data.get("category") not in ["Network", "Phone"]:
        return jsonify({"error": "Invalid category"}), 400

    problem = Problem(
        user_id=data.get("user_id"),
        category=data.get("category"),
        text=data.get("text")
    )
    db.session.add(problem)
    db.session.commit()
    return jsonify({
        "id": problem.id,
        "text": problem.text,
        "category": problem.category,
        "solved": problem.solved
    }), 201

# Get all problems (optional category filter)
@problems_bp.route("/", methods=["GET"])
def get_problems():
    category = request.args.get("category")
    query = Problem.query
    if category:
        query = query.filter_by(category=category)
    problems = query.order_by(Problem.created_at.desc()).all()
    results = []
    for p in problems:
        user = User.query.get(p.user_id)
        results.append({
            "id": p.id,
            "user_id": p.user_id,
            "username": user.username if user else "Anonymous",
            "category": p.category,
            "text": p.text,
            "solved": p.solved,
            "badge": user.badge_level() if user else "No Badge"
        })
    return jsonify(results), 200

# Mark a problem as solved and update user badge
@problems_bp.route("/solve/<int:problem_id>", methods=["POST"])
def solve_problem(problem_id):
    problem = Problem.query.get_or_404(problem_id)
    if problem.solved:
        return jsonify({"message": "Problem already solved"}), 400

    problem.solved = True
    user = User.query.get(problem.user_id)
    user.solved_issues += 1
    db.session.commit()
    return jsonify({
        "message": f"Problem {problem_id} marked as solved",
        "user_solved_issues": user.solved_issues,
        "badge": user.badge_level()
    })
