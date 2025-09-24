from transformers import pipeline

def gerar_resumo(texto: str, max_palavras: int = 100):
    """Gera um resumo do texto usando IA"""
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    resumo = summarizer(texto, max_length=max_palavras, min_length=30, do_sample=False)
    return resumo[0]['summary_text']

if __name__ == "__main__":
    print("=== Gerador de Resumos com IA ===")
    escolha = input("Digite [1] para colar texto ou [2] para carregar de um arquivo: ")

    if escolha == "1":
        texto = input("\nCole o texto que deseja resumir:\n")
    elif escolha == "2":
        caminho = input("Digite o caminho do arquivo (ex: exemplos/texto_exemplo.txt): ")
        with open(caminho, "r", encoding="utf-8") as f:
            texto = f.read()
    else:
        print("Opção inválida!")
        exit()

    resumo = gerar_resumo(texto)
    print("\n=== Resumo Gerado ===")
    print(resumo)
