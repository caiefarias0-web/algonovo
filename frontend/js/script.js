/* Algo Novo — interações do frontend */

// Acha os elementos na página e guarda cada um numa caixa (variável).
const planeta = document.querySelector(".planeta");
const olhoEsquerdo = document.querySelector(".olho-esquerdo");
const olhoDireito = document.querySelector(".olho-direito");
const pupilaEsquerda = document.querySelector(".olho-esquerdo .pupila");
const pupilaDireita = document.querySelector(".olho-direito .pupila");

document.addEventListener("mousemove", function (evento) {
  const x = evento.clientX;
  const y = evento.clientY;

  const retangulo = planeta.getBoundingClientRect();
  const centroX = retangulo.left + retangulo.width / 2;
  const centroY = retangulo.top + retangulo.height / 2;

  const diferencaX = (x - centroX) * 0.12;
  const diferencaY = (y - centroY) * 0.12;
  const limite = 12;
  const movimentoPupilaX = Math.max(-limite, Math.min(limite, diferencaX * 0.35));
  const movimentoPupilaY = Math.max(-limite, Math.min(limite, diferencaY * 0.35));
  pupilaEsquerda.style.transform = `translate(${movimentoPupilaX}px, ${movimentoPupilaY}px)`;
  pupilaDireita.style.transform = `translate(${movimentoPupilaX}px, ${movimentoPupilaY}px)`;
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