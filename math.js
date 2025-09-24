import readline from "readline/promises";
import { stdin as input, stdout as output } from "process";

const rl = readline.createInterface({ input, output });

async function main() {
  const resposta = await rl.question("Digite algo: ");
  console.log("Você digitou:", resposta);
  rl.close();
}
//var questao = await main();


async function chamarAPI() {  
  try {
      var response = await fetch("https://brasilapi.com.br/api/cep/v2/" + main());
      
    if (!response.ok) {
      throw new Error("Erro na requisição: " + response.status);
    }

    const data = await response.json();
    //console.log("Dados recebidos:", data);
    return data;
  } catch (error) {
    console.error("Erro:", error);
  }
}


chamarAPI();

var teste = await chamarAPI()


console.log(teste);


