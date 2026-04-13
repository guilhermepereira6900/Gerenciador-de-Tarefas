import json
import os
from datetime import datetime

# Nome do arquivo onde os dados serão salvos
ARQUIVO_DADOS = "tarefas.json"

def carregar_tarefas():
    """Carrega as tarefas do arquivo JSON. Se não existir, retorna lista vazia."""
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_tarefas(tarefas):
    """Salva a lista de tarefas no arquivo JSON."""
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)

def exibir_menu():
    print("\n--- 🚀 Gerenciador Pro v2.0 ---")
    print("1. Adicionar nova tarefa")
    print("2. Listar tarefas")
    print("3. Marcar como concluída")
    print("4. Excluir tarefa")
    print("5. Sair")
    print("-------------------------------")

def principal():
    tarefas = carregar_tarefas()

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção (1-5): ")

        if opcao == '1':
            descricao = input("O que precisa fazer? ")
            prazo = input("Qual o prazo? (Ex: 25/12 ou 'Hoje'): ")
            
            tarefas.append({
                "descricao": descricao, 
                "concluida": False,
                "prazo": prazo,
                "criado_em": datetime.now().strftime("%d/%m/%Y %H:%M")
            })
            salvar_tarefas(tarefas)
            print("✅ Tarefa salva com sucesso!")

        elif opcao == '2':
            if not tarefas:
                print("📭 Lista vazia.")
            else:
                print("\n📌 Suas Tarefas:")
                for i, t in enumerate(tarefas):
                    status = "[X]" if t["concluida"] else "[ ]"
                    print(f"{i + 1}. {status} {t['descricao']} (Prazo: {t['prazo']})")

        elif opcao == '3':
            if not tarefas:
                print("📭 Nada para concluir.")
            else:
                try:
                    indice = int(input("Número da tarefa concluída: ")) - 1
                    if 0 <= indice < len(tarefas):
                        tarefas[indice]["concluida"] = True
                        salvar_tarefas(tarefas)
                        print("🎉 Tarefa atualizada!")
                    else:
                        print("⚠️ Número inválido.")
                except ValueError:
                    print("⚠️ Digite um número.")

        elif opcao == '4':
            if not tarefas:
                print("📭 Nada para excluir.")
            else:
                try:
                    indice = int(input("Número da tarefa para deletar: ")) - 1
                    if 0 <= indice < len(tarefas):
                        removida = tarefas.pop(indice)
                        salvar_tarefas(tarefas)
                        print(f"🗑️ '{removida['descricao']}' foi removida!")
                    else:
                        print("⚠️ Número inválido.")
                except ValueError:
                    print("⚠️ Digite um número.")

        elif opcao == '5':
            print("Dados salvos. Até logo! 🚀")
            break
        else:
            print("⚠️ Opção inválida.")

if __name__ == "__main__":
    principal()