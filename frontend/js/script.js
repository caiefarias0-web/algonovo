/* Algo Novo — interações do frontend */

// Acha os elementos na página e guarda cada um numa caixa (variável).
const planeta = document.querySelector(".planeta");
const olhoEsquerdo = document.querySelector(".olho-esquerdo");
const olhoDireito = document.querySelector(".olho-direito");

document.addEventListener("mousemove", function (evento) {
  const x = evento.clientX;
  const y = evento.clientY;

  const retangulo = planeta.getBoundingClientRect();
  const centroX = retangulo.left + retangulo.width / 2;
  const centroY = retangulo.top + retangulo.height / 2;

  const diferencaX = (x - centroX) * 0.12;
  const diferencaY = (y - centroY) * 0.12;
  const limite = 16;
  const movimentoOlhoX = Math.max(-limite, Math.min(limite, diferencaX * 0.25));
  const movimentoOlhoY = Math.max(-limite, Math.min(limite, diferencaY * 0.25));
  olhoEsquerdo.style.transform = `translate(${movimentoOlhoX}px, ${movimentoOlhoY}px)`;
  olhoDireito.style.transform = `translate(${movimentoOlhoX}px, ${movimentoOlhoY}px)`;
  planeta.style.transform = `rotateY(${diferencaX * 0.08}deg) rotateX(${-diferencaY * 0.08}deg)`;
});

const BotaoTestar= document.querySelector("#btn-testar");

BotaoTestar.addEventListener("click", async function () {
const resposta = await fetch("/api/status");
const dados = await resposta.json();

console.log("Resposta da API:", dados);
const campoResultado = document.querySelector("#resultado-api");
campoResultado.textContent = "Backend diz: " + dados.mensagem;
});