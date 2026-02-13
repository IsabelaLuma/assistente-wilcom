import pyembroidery
import os

class EmbroideryAnalyzer:
    def __init__(self):
        pass

    def analyze_file(self, file_path):
        """
        Analisa um arquivo de bordado para extrair estatísticas básicas.
        Isso ajuda o app a 'entender' o que foi criado.
        """
        if not os.path.exists(file_path):
            print(f"Arquivo {file_path} não encontrado.")
            return None

        try:
            pattern = pyembroidery.read(file_path)
            if not pattern:
                print("Padrão não pôde ser lido ou está vazio.")
                return None
            stats = {
                "stitches": pattern.count_stitches(),
                "colors": pattern.count_color_changes(),
                "bounds": pattern.bounds(), # (min_x, min_y, max_x, max_y)
            }
            print(f"Análise concluída: {stats['stitches']} pontos, {stats['colors']} cores.")
            return stats
        except Exception as e:
            print(f"Erro ao analisar arquivo: {e}")
            return None

    def compare_patterns(self, path1, path2):
        """
        Compara dois arquivos para ver o que mudou (ex: antes e depois de uma ação).
        """
        s1 = self.analyze_file(path1)
        s2 = self.analyze_file(path2)
        
        if s1 and s2:
            diff = s2["stitches"] - s1["stitches"]
            print(f"Diferença de pontos: {diff}")
            return diff
        return 0

if __name__ == "__main__":
    analyzer = EmbroideryAnalyzer()
    # Exemplo de uso: analyzer.analyze_file("caminho/para/seu/arquivo.dst")
