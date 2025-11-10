# -*- coding: utf-8 -*-
"""
Script automático de criação de shapefile padrão XAG
Autor: Tiago / ChatGPT
Função: cria shapefile no mesmo diretório do projeto, com base no nome da pasta onde o projeto está salvo
"""

from qgis.core import (
    QgsVectorLayer,
    QgsField,
    QgsProject,
    QgsVectorFileWriter,
    QgsMessageLog,
    Qgis
)
from qgis.PyQt.QtCore import QVariant
import os

# === 1. Localiza caminho e nome do projeto atual ===
project = QgsProject.instance()
project_path = project.fileName()

if not project_path:
    raise Exception("⚠️ Salve o projeto antes de executar o script.")

# Diretório onde o projeto está salvo
project_dir = os.path.dirname(project_path)

# Nome da pasta (ex: "Talhao01")
folder_name = os.path.basename(project_dir)

# Caminho completo do shapefile
shp_path = os.path.join(project_dir, f"{folder_name}.shp")

# === 2. Cria camada Shapefile com campos padrão ===
layer = QgsVectorLayer("Polygon?crs=EPSG:4326", folder_name, "memory")
prov = layer.dataProvider()

prov.addAttributes([
    QgsField("Name", QVariant.String),
    QgsField("type", QVariant.String)
])
layer.updateFields()

# === 3. Salva camada como Shapefile no diretório do projeto ===
error = QgsVectorFileWriter.writeAsVectorFormat(
    layer,
    shp_path,
    "UTF-8",
    layer.crs(),
    "ESRI Shapefile"
)

if error != QgsVectorFileWriter.NoError:
    raise Exception(f"❌ Erro ao salvar shapefile: {error}")

# === 4. Adiciona camada ao projeto ===
new_layer = QgsVectorLayer(shp_path, folder_name, "ogr")
QgsProject.instance().addMapLayer(new_layer)

# === 5. Aplica estilo padrão (caso exista) ===
style_path = os.path.expanduser(r"C:\Users\<SeuUsuario>\Documents\QGIS_styles\estilo_xag.qml")
if os.path.exists(style_path):
    new_layer.loadNamedStyle(style_path)
    new_layer.triggerRepaint()
    QgsMessageLog.logMessage("🎨 Estilo 'estilo_xag.qml' aplicado com sucesso.", "createShp", Qgis.Info)
else:
    QgsMessageLog.logMessage("⚠️ Arquivo de estilo não encontrado. Verifique o diretório C:\\Users\\<SeuUsuario>\\Documents\\QGIS_styles", "createShp", Qgis.Warning)

# === 6. Mensagem de sucesso no log e no console ===
QgsMessageLog.logMessage(
    f"✅ Shapefile '{folder_name}.shp' criado com sucesso em: {project_dir}",
    "createShp",
    Qgis.Info
)
print(f"✅ Shapefile criado: {shp_path}")
