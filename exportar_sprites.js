const fs = require("fs");
const path = require("path");
const { Persona } = require("megaten");

const destino = path.join(__dirname, "static", "sprites");
fs.mkdirSync(destino, { recursive: true });

let salvos = 0;
let semImagem = 0;
let repetidos = 0;
const usados = new Set();

for (const p of Persona.array) {
  if (!p.image) {
    semImagem++;
    continue;
  }

  const chave = p.name.toLowerCase();
  if (usados.has(chave)) {
    repetidos++;
    continue;
  }
  usados.add(chave);

  const img = p.image;
  const ehJpg = img[0] === 0xff && img[1] === 0xd8;
  const ext = ehJpg ? "jpg" : "png";

  fs.writeFileSync(path.join(destino, `${p.name}.${ext}`), img);
  salvos++;
}

console.log(`Salvos: ${salvos}`);
console.log(`Sem imagem: ${semImagem}`);
console.log(`Nomes repetidos (ignorados): ${repetidos}`);