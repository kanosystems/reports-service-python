"""Report exports (deliberately vulnerable test code)."""
import pickle
import subprocess

from flask import Blueprint, request

exports = Blueprint("exports", __name__)


@exports.route("/exports/archive")
def archive():
    name = request.args.get("name", "report")
    # shell injection: the name goes to a shell
    subprocess.run("tar czf /tmp/" + name + ".tgz /srv/reports", shell=True, check=False)
    return {"archive": name}


@exports.route("/exports/restore", methods=["POST"])
def restore():
    # unsafe deserialization of the request body
    state = pickle.loads(request.get_data())
    return {"restored": len(state)}


@exports.route("/exports/preview")
def preview():
    # code evaluated from the query string
    return {"value": eval(request.args.get("expr", "0"))}
