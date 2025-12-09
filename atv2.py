chamado = {
"equipamento": "Servidor Principal",
"tempo_parado_horas": 5,
"setor": "Financeiro",
"status": "aberto"
}

if chamado["equipamento"] == "Servidor Principal" or chamado["tempo_parado_horas"] >  4:
    print(f"Prioridade P1 - Crítica:",chamado["equipamento"])
elif chamado["setor"] == "Financeiro" and chamado["tempo_parado_horas"] > 1:
    print(f"Prioridade P2 - Alta:",chamado["equipamento"])
else:
    print("Prioridade P3 - Normal")