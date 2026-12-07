/* =========================================================
   My Nassau Academy — ponte entre as páginas e a API Python
   Carregue ANTES do script da página:  <script src="api.js"></script>
   ========================================================= */

const SESSAO = "nassau-sessao";

// guarda / lê / apaga quem está logado (token + nome + perfil)
const sessao = {
  salvar: (dados) => sessionStorage.setItem(SESSAO, JSON.stringify(dados)),
  ler: () => {
    try {
      return JSON.parse(sessionStorage.getItem(SESSAO));
    } catch (e) {
      return null;
    }
  },
  sair: () => sessionStorage.removeItem(SESSAO),
};

// Chama a API. Exemplo:  const turmas = await api("GET", "/api/professor/turmas");
async function api(metodo, caminho, corpo) {
  const dados = sessao.ler();
  let resposta;
  try {
    resposta = await fetch(caminho, {
      method: metodo,
      headers: {
        "Content-Type": "application/json",
        ...(dados ? { Authorization: "Bearer " + dados.token } : {}),
      },
      body: corpo === undefined ? undefined : JSON.stringify(corpo),
    });
  } catch (e) {
    throw new Error(
      "Não consegui falar com o servidor. Abra o site pelo iniciar.bat (http://127.0.0.1:5000).",
    );
  }

  const json = await resposta.json().catch(() => ({}));

  // token expirou ou não está logado -> volta pro início
  if (resposta.status === 401 && caminho !== "/api/login") {
    sessao.sair();
    location.href = "index.html";
    throw new Error(json.erro || "Faça login novamente.");
  }
  if (!resposta.ok) throw new Error(json.erro || "Erro inesperado.");
  return json;
}

// Use no topo de cada página protegida: exige estar logado com o perfil certo
function exigirPerfil(perfil) {
  const dados = sessao.ler();
  if (!dados || dados.perfil !== perfil) {
    location.href = "index.html";
    return null;
  }
  return dados;
}

// o botão SAIR apaga a sessão
document.querySelectorAll(".sair").forEach((a) =>
  a.addEventListener("click", () => sessao.sair()),
);
