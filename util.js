/* =========================================================
   My Nassau Academy — funções de apoio usadas pelas páginas
   (formatação, datas, média). Carregue DEPOIS do api.js.
   Os dados em si vêm do banco, pela API.
   ========================================================= */

// evita que caracteres como & ou < quebrem a página
const esc = (s) =>
  String(s).replace(
    /[&<>"']/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c],
  );
const escHtml = esc;

// 8.5 -> "8,5"  ·  null -> "—"
const fmtNota = (v) =>
  typeof v === "number" ? v.toFixed(1).replace(".", ",") : "—";

// pesos de cada avaliação (têm que ser os mesmos do app.py)
const PESOS = { av1: 4, av2: 4, trabalho: 2 };

// média ponderada; avaliação em branco (null) não entra na conta
function mediaDe(notas) {
  let soma = 0;
  let pesos = 0;
  for (const k of Object.keys(PESOS)) {
    if (typeof notas[k] === "number") {
      soma += notas[k] * PESOS[k];
      pesos += PESOS[k];
    }
  }
  return pesos ? soma / pesos : null;
}

// "8,5" / "8.5" / "" -> { ok, valor }   (aceita de 0 a 10)
function lerNota(texto) {
  const t = String(texto).trim().replace(",", ".");
  if (t === "") return { ok: true, valor: null };
  if (!/^\d+(\.\d+)?$/.test(t)) return { ok: false };
  const v = Number(t);
  if (v < 0 || v > 10) return { ok: false };
  return { ok: true, valor: Math.round(v * 10) / 10 };
}

// ---------- datas ----------
const MESES = [
  "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
  "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro",
];
const SEMANA = [
  "Domingo", "Segunda-feira", "Terça-feira", "Quarta-feira",
  "Quinta-feira", "Sexta-feira", "Sábado",
];
const pad = (x) => String(x).padStart(2, "0");
const paraISO = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
const deISO = (iso) => {
  const [a, m, d] = iso.split("-").map(Number);
  return new Date(a, m - 1, d);
};
const dataBR = (iso) => iso.split("-").reverse().join("/");

// a disciplina/turma escolhida chega na URL como ?d=3 (é o id no banco)
function idDaUrl() {
  const n = parseInt(new URLSearchParams(location.search).get("d"), 10);
  return n > 0 ? n : null;
}

// mostra o nome de quem entrou no topo das páginas
(function () {
  const dados = sessao.ler();
  if (!dados) return;
  document
    .querySelectorAll("[data-aluno],[data-professor]")
    .forEach((el) => (el.textContent = dados.nome));
})();
