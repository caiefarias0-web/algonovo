/* Algo Novo — interações do frontend */

const planeta = document.querySelector(".planeta");
const pupilaEsquerda = document.querySelector(".olho-esquerdo .pupila");
const pupilaDireita = document.querySelector(".olho-direito .pupila");
const botaoTestar = document.querySelector("#btn-testar");
const campoResultado = document.querySelector("#resultado-api");
const movimentoReduzido = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

if (planeta && pupilaEsquerda && pupilaDireita && !movimentoReduzido) {
  document.addEventListener("mousemove", function (evento) {
    const retangulo = planeta.getBoundingClientRect();
    const centroX = retangulo.left + retangulo.width / 2;
    const centroY = retangulo.top + retangulo.height / 2;

    const diferencaX = (evento.clientX - centroX) * 0.12;
    const diferencaY = (evento.clientY - centroY) * 0.12;
    const limite = 12;
    const movimentoX = Math.max(-limite, Math.min(limite, diferencaX * 0.35));
    const movimentoY = Math.max(-limite, Math.min(limite, diferencaY * 0.35));

    pupilaEsquerda.style.transform = `translate(${movimentoX}px, ${movimentoY}px)`;
    pupilaDireita.style.transform = `translate(${movimentoX}px, ${movimentoY}px)`;
    planeta.style.transform = `rotateY(${diferencaX * 0.08}deg) rotateX(${-diferencaY * 0.08}deg)`;
  });
}

if (botaoTestar && campoResultado) {
  botaoTestar.addEventListener("click", async function () {
    botaoTestar.disabled = true;
    campoResultado.textContent = "Consultando…";
    campoResultado.className = "estado-carregando";

    try {
      const resposta = await fetch("/api/status", {
        headers: { Accept: "application/json" },
      });

      if (!resposta.ok) {
        throw new Error("HTTP " + resposta.status);
      }

      const dados = await resposta.json();

      if (dados.status !== "ok" || typeof dados.mensagem !== "string") {
        throw new Error("Formato inesperado");
      }

      campoResultado.textContent = "API online: " + dados.mensagem;
      campoResultado.className = "estado-sucesso";
    } catch (erro) {
      campoResultado.textContent =
        "Não foi possível consultar a API no momento.";
      campoResultado.className = "estado-erro";
    } finally {
      botaoTestar.disabled = false;
    }
  });
}
