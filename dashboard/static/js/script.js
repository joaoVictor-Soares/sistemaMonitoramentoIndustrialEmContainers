async function buscarSensores() {
    try{
        const response = await fetch("http://localhost:5002/coletar", {
            method:"POST"
        })

        const mensagem = await response.json()
        console.log(mensagem.mensagem)

        dadosSensores();
    }
    catch (error){
        console.log(error)
    }
}

async function dadosSensores() {
    try{
        const response = await fetch("http://localhost:5002/historico")

        const dados = await response.json()
        console.log(dados)
        const ultimoDado = dados[dados.length - 1]

        document.getElementById("tagTemperatura").innerHTML = ultimoDado.temperatura
        document.getElementById("tagUmidade").innerHTML = ultimoDado.umidade

    }
    catch (error){
        console.log(error)
    }
}

document.getElementById('botaoAtualizar').addEventListener("click", (e) => {
    e.preventDefault();

    buscarSensores()


})