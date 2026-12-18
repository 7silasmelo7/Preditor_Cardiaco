from typing import Any, List, Optional
from pydantic import BaseModel, ConfigDict, model_validator


class PacienteSchema(BaseModel):
    """Define como um novo paciente a ser avaliado deve ser representado."""

    model_config = ConfigDict(extra="ignore")

    age: Optional[float] = None
    sex: Optional[float] = None
    cp: Optional[float] = None
    trestbps: Optional[float] = None
    chol: Optional[float] = None
    fbs: Optional[float] = None
    restecg: Optional[float] = None
    thalach: Optional[float] = None
    exang: Optional[float] = None
    oldpeak: Optional[float] = None
    slope: Optional[float] = None
    ca: Optional[float] = None
    thal: Optional[float] = None

    @model_validator(mode="before")
    @classmethod
    def _converter_vazios_e_numeros(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        normalizado = {}
        for chave, valor in data.items():
            if isinstance(valor, str) and valor.strip() == "":
                normalizado[chave] = None
            else:
                normalizado[chave] = valor
        return normalizado

    @classmethod
    def from_payload(cls, payload: Any) -> tuple[bool, Optional[str], Optional["PacienteSchema"]]:
        if not isinstance(payload, dict) or not payload:
            return False, "O corpo da requisição deve ser um objeto JSON não vazio.", None
        try:
            instancia = cls.model_validate(payload)
            return True, None, instancia
        except Exception as exc:
            return False, f"Payload inválido: {exc}", None

    def to_model_dict(self) -> dict[str, Optional[float]]:
        FEATURE_KEYS = [
            "age",
            "sex",
            "cp",
            "trestbps",
            "chol",
            "fbs",
            "restecg",
            "thalach",
            "exang",
            "oldpeak",
            "slope",
            "ca",
            "thal",
        ]
        dump = self.model_dump(exclude_none=False)
        return {k: dump.get(k) for k in FEATURE_KEYS}


class PacienteBuscaSchema(BaseModel):
    """Define como deve ser a estrutura que representa a busca de paciente."""

    id: Optional[int] = None
    nome: Optional[str] = None


class PacienteDelSchema(BaseModel):
    """Define como deve ser a estrutura de retorno após remoção de paciente."""

    message: str
    id: Optional[int] = None
    nome: Optional[str] = None


class PacienteViewSchema(BaseModel):
    """Define como um paciente avaliado/salvo será retornado."""

    model_config = ConfigDict(from_attributes=True, extra="allow")

    id: Optional[int] = None
    nome: Optional[str] = None
    previsao: int
    diagnostico_binario: str
    features: dict[str, Optional[float]] = {}


class ListaPacientesSchema(BaseModel):
    """Define como uma listagem de pacientes será retornada."""

    pacientes: List[PacienteViewSchema]


def _extrair_nome(origem: Any) -> Optional[str]:
    if isinstance(origem, dict):
        for chave in ("nome", "name"):
            valor = origem.get(chave)
            if valor is not None:
                texto = str(valor).strip()
                if texto:
                    return texto
        return None

    for atributo in ("nome", "name"):
        valor = getattr(origem, atributo, None)
        if valor is not None:
            texto = str(valor).strip()
            if texto:
                return texto
    return None


def apresenta_paciente(paciente: Any) -> dict:
    """Retorna uma representação do paciente seguindo o padrão PacienteViewSchema."""
    if isinstance(paciente, dict):
        features = paciente.get("features")
        if features is None:
            features = {
                k: v
                for k, v in paciente.items()
                if k not in {"id", "nome", "name", "previsao", "diagnostico_binario"}
            }
        previsao = int(paciente.get("previsao", 0))
        diagnostico = paciente.get("diagnostico_binario") or (
            "Risco de doença coronária"
            if previsao == 1
            else "Sem indicativo de doença coronária"
        )
        return {
            "id": paciente.get("id"),
            "nome": _extrair_nome(paciente),
            "previsao": previsao,
            "diagnostico_binario": diagnostico,
            "features": features,
        }

    previsao = int(getattr(paciente, "previsao", 0))
    diagnostico = getattr(paciente, "diagnostico_binario", None) or (
        "Risco de doença coronária"
        if previsao == 1
        else "Sem indicativo de doença coronária"
    )
    return {
        "id": getattr(paciente, "id", None),
        "nome": _extrair_nome(paciente),
        "previsao": previsao,
        "diagnostico_binario": diagnostico,
        "features": getattr(paciente, "features", {}) or {},
    }


def apresenta_pacientes(pacientes: List[Any]) -> dict:
    """Retorna uma representação da lista de pacientes seguindo ListaPacientesSchema."""
    return {"pacientes": [apresenta_paciente(p) for p in pacientes]}


def validar_payload_paciente(payload: Any) -> tuple[bool, Optional[str], dict[str, Optional[float]]]:
    """Helper compatível com o fluxo do /predict."""
    valido, erro, schema = PacienteSchema.from_payload(payload)
    if not valido or schema is None:
        return False, erro, {}
    return True, None, schema.to_model_dict()