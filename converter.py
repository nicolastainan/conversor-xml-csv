import os
import xml.etree.ElementTree as ET
import csv

def xml_para_csv(pasta_xml, arquivo_saida_csv):
    with open(arquivo_saida_csv, mode='w', encoding='utf-8', newline='') as csv_file:
        writer = csv.writer(csv_file, delimiter=';')
        writer.writerow(['Nome', 'E-mail', 'Telefone']) # Cabeçalho
        
        if not os.path.exists(pasta_xml):
            print(f"Pasta {pasta_xml} não encontrada.")
            return

        for arquivo in os.listdir(pasta_xml):
            if arquivo.endswith('.xml'):
                caminho = os.path.join(pasta_xml, arquivo)
                try:
                    tree = ET.parse(caminho)
                    root = tree.getroot()
                    
                    for elemento in root.iter():
                        # Busca pelas tags (ajuste se seu XML usar nomes diferentes)
                        nome = elemento.findtext('nome') or elemento.findtext('name') or ""
                        email = elemento.findtext('email') or elemento.findtext('mail') or ""
                        telefone = elemento.findtext('telefone') or elemento.findtext('phone') or ""
                        
                        if nome or email or telefone:
                            writer.writerow([nome.strip(), email.strip(), telefone.strip()])
                except Exception as e:
                    print(f"Erro no arquivo {arquivo}: {e}")

if __name__ == "__main__":
    xml_para_csv("xml_inputs", "dados_extraidos.csv")
