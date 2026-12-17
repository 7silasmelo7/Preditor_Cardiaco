const API_BASE = "http://127.0.0.1:5000";
const PREDICT_URL = `${API_BASE}/predict`;
const HEALTH_URL = `${API_BASE}/health`;
const PACIENTES_URL = `${API_BASE}/pacientes`;

//lista para refletir exatamente as features numéricas de X no seu doenca_coronaria.csv
const FEATURES = [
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
  "thal"
];

//Nomes exibidos na página sem modificar as chaves enviadas à API
const FEATURE_LABELS = {
  age: "idade",
  sex: "sexo",
  cp: "Dor no peito",
  trestbps: "Pressão arterial em repouso",
  chol: "Colesterol",
  fbs: "Açúcar no sangue em jejum",
  restecg: "Eletrocardiograma em repouso",
  thalach: "Frequência cardíaca máxima",
  exang: "Exercício induzido por angina",
  oldpeak: "Diferença entre repouso e pico do exercício",
  slope: "Tendência do segmento ST do pico do exercício",
  ca: "Fluoroscopia",
  thal: "Cintilografia"
};

// Opções de seleção (renderizadas como <select>; os valores numéricos vão no payload)
const FEATURE_OPTIONS = {
  sex: [
    { value: 1, label: "Masculino" },
    { value: 0, label: "Feminino" }
  ],
  cp: [
    { value: 1, label: "Angina típica" },
    { value: 2, label: "Angina atípica" },
    { value: 3, label: "Dor não-anginal" },
    { value: 4, label: "Assintomático" }
  ],
  exang: [
    { value: 1, label: "Dor no peito" },
    { value: 0, label: "Sem dor no peito" }
  ],
  restecg: [
    { value: 0, label: "Normal" },
    { value: 1, label: "Anormal" },
    { value: 2, label: "Hipertrofia" }
  ],
  slope: [
    { value: 1, label: "Ascendente" },
    { value: 2, label: "Plana" },
    { value: 3, label: "Descendente" }
  ],
  ca: [
    { value: 1, label: "Uniarterial" },
    { value: 2, label: "Biarterial" },
    { value: 3, label: "Triarterial" }
  ],
  thal: [
    { value: 3, label: "Normal" },
    { value: 6, label: "Defeito fixo" },
    { value: 7, label: "Defeito reversível" }
  ]
};

function getFeatureLabel(feat) {
  return FEATURE_LABELS[feat] ?? feat;
}

const fieldsContainer = document.getElementById("fields-container");
const form = document.getElementById("predict-form");
const btnClear = document.getElementById("btn-clear");
const resultBox = document.getElementById("result-box");
const resultText = document.getElementById("result-text");
const resultRaw = document.getElementById("result-raw");
const statusBanner = document.getElementById("api-status");
const pacientesLista = document.getElementById("pacientes-lista");

function renderFields() {
  fieldsContainer.innerHTML = "";
  FEATURES.forEach((feat, idx) => {
    const wrapper = document.createElement("div");
    wrapper.className = "field";

    const inputId = `feat-${idx}`;

    const label = document.createElement("label");
    label.setAttribute("for", inputId);
    label.textContent = getFeatureLabel(feat);

    const opcoes = FEATURE_OPTIONS[feat];
    let control;

    if (opcoes && opcoes.length > 0) {
      control = document.createElement("select");
      control.id = inputId;
      control.name = feat;

      const placeholderOpt = document.createElement("option");
      placeholderOpt.value = "";
      placeholderOpt.textContent = "Selecione...";
      control.appendChild(placeholderOpt);

      opcoes.forEach((opt) => {
        const optionEl = document.createElement("option");
        optionEl.value = String(opt.value);
        optionEl.textContent = opt.label;
        control.appendChild(optionEl);
      });
    } else {
      control = document.createElement("input");
      control.type = "number";
      control.step = "any";
      control.id = inputId;
      control.name = feat;
      control.placeholder = "0";
    }

    wrapper.appendChild(label);
    wrapper.appendChild(control);
    fieldsContainer.appendChild(wrapper);
  });
}

async function verificarConexaoApi() {
  if (!statusBanner) return;

  statusBanner.className = "status-banner status-checking";
  statusBanner.textContent = "Verificando conexão com a API...";

  try {
    const resp = await fetch(HEALTH_URL, { method: "GET" });
    if (!resp.ok) {
      throw new Error(`HTTP ${resp.status}`);
    }
    statusBanner.className = "status-banner status-online";
    statusBanner.textContent = `API conectada (${API_BASE})`;
  } catch (err) {
    statusBanner.className = "status-banner status-offline";
    statusBanner.textContent = `Aviso: não foi possível conectar à API em ${API_BASE}. Verifique se o Flask está rodando.`;
  }
}

async function carregarPacientesSalvos() {
  if (!pacientesLista) return;

  try {
    const resp = await fetch(PACIENTES_URL, { method: "GET" });
    if (!resp.ok) return;
    const data = await resp.json();
    const lista = data.pacientes || [];

    if (lista.length === 0) {
      pacientesLista.innerHTML = "<p>Nenhum registro salvo no banco ainda.</p>";
      return;
    }

    pacientesLista.innerHTML = lista
      .map(
        (p) => `
          <div class="paciente-item">
            <strong>#${p.id}</strong> — ${p.diagnostico_binario} (classe: ${p.previsao})
            <small>idade: ${p.features?.age ?? "-"}, chol: ${p.features?.chol ?? "-"}</small>
          </div>
        `
      )
      .join("");
  } catch (_) {
    // Mantém o aviso principal de conexão caso a API esteja indisponível
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const payload = {};
  FEATURES.forEach((feat, idx) => {
    const val = document.getElementById(`feat-${idx}`).value;
    payload[feat] = val === "" ? null : Number(val);
  });

  const nomeInput = document.getElementById("paciente-nome");
  if (nomeInput && nomeInput.value.trim() !== "") {
    payload.name = nomeInput.value.trim();
  }

  resultBox.classList.remove("hidden", "error", "ok");
  resultText.textContent = "Consultando e salvando no banco...";
  resultRaw.textContent = "";

  try {
    const response = await fetch(PREDICT_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const data = await response.json();
    if (!response.ok) {
      resultBox.classList.add("error");
      resultText.textContent = data.erro || "Erro na requisição.";
      resultRaw.textContent = JSON.stringify(data, null, 2);
      return;
    }

    resultBox.classList.add("ok");
    resultText.textContent = `${data.diagnostico_binario} (classe: ${data.previsao} | ID salvo: ${data.id})`;
    resultRaw.textContent = JSON.stringify(data, null, 2);
    await verificarConexaoApi();
    await carregarPacientesSalvos();
  } catch (err) {
    resultBox.classList.add("error");
    resultText.textContent = "Não foi possível conectar à API Flask.";
    resultRaw.textContent = String(err);
    await verificarConexaoApi();
  }
});

btnClear.addEventListener("click", () => {
  form.reset();
  resultBox.classList.add("hidden");
});

renderFields();
verificarConexaoApi();
carregarPacientesSalvos();