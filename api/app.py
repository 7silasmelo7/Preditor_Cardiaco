from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from model.base import SessionLocal, init_db
from model.modelo import ModeloCardiaco
from model.paciente import Paciente
from schemas.paciente_schema import validar_payload_paciente

BASE_DIR = Path(__file__).resolve().parent
FRONT_DIR = BASE_DIR.parent / "front"

app = Flask(__name__, static_folder=str(FRONT_DIR), static_url_path="")
CORS(app)

init_db()
modelo = ModeloCardiaco()


@app.get("/health")
def health():
    return jsonify({"status": "ok", "servico": "api-doenca-cardiaca"}), 200


@app.get("/pacientes")
def listar_pacientes():
    db = SessionLocal()
    try:
        registros = db.query(Paciente).order_by(Paciente.id.desc()).all()
        return jsonify({"pacientes": [r.to_dict() for r in registros]}), 200
    except Exception as exc:
        return jsonify({"erro": f"Falha ao buscar pacientes: {exc}"}), 500
    finally:
        db.close()


@app.post("/predict")
def predict():
    payload = request.get_json(silent=True)
    valido, erro, dados = validar_payload_paciente(payload)
    if not valido:
        return jsonify({"erro": erro}), 400

    try:
        resultado = modelo.prever(dados)
        pred = int(resultado[0])
        diagnostico = (
            "Risco de doença coronária"
            if pred == 1
            else "Sem indicativo de doença coronária"
        )

        nome_paciente = None
        if isinstance(payload, dict) and payload.get("name"):
            nome_paciente = str(payload["name"]).strip()

        db = SessionLocal()
        try:
            registro = Paciente(
                name=nome_paciente,
                age=dados.get("age"),
                sex=dados.get("sex"),
                cp=dados.get("cp"),
                trestbps=dados.get("trestbps"),
                chol=dados.get("chol"),
                fbs=dados.get("fbs"),
                restecg=dados.get("restecg"),
                thalach=dados.get("thalach"),
                exang=dados.get("exang"),
                oldpeak=dados.get("oldpeak"),
                slope=dados.get("slope"),
                ca=dados.get("ca"),
                thal=dados.get("thal"),
                outcome=pred,
            )
            db.add(registro)
            db.commit()
            db.refresh(registro)
            paciente_id = registro.id
        finally:
            db.close()

        return jsonify({
            "id": paciente_id,
            "previsao": pred,
            "diagnostico_binario": diagnostico,
        }), 200
    except ValueError as exc:
        return jsonify({"erro": str(exc)}), 422
    except Exception as exc:
        return jsonify({"erro": f"Falha ao processar previsão: {exc}"}), 500


@app.get("/")
def index():
    return send_from_directory(FRONT_DIR, "index.html")


if __name__ == "__main__":
    # Porta 5000 evita conflitos comuns de permissão em portas restritas no Windows
    app.run(host="127.0.0.1", port=5000, debug=True)