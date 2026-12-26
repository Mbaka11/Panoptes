#Requires -Version 7.2
param(
 [ValidateSet('01','02','03','04','park','science','environment','architecture')]
 [string[]]$Tasks = @('01','02','03','04','park','science'),
 [ValidateRange(1,6)][int]$Parallelism = 3
)
$ErrorActionPreference = 'Stop'
$missions = @{
 'environment' = 'Rédige en Markdown français un protocole de réception du banc virtuel civil de Panoptes. Webots R2027a, parc, bus et voiture jouets, deux caméras fixes 640x360 à 20 Hz, 160 images, trois ambiances day gold fog. Proposition de mode diagnostic monochrome et mesure de luminosité moyenne sur caméra fixe, référence de simulation cachée à analyse image. Tests concrets de synchronisation des vues, changement ambiance, pause et reprise, limites pour passage à une webcam. 450 mots maximum, aucun résultat inventé.'
 'architecture' = 'Écris un cahier des charges de construction en français pour une station de bureau fixe autonome de mesure de luminosité sur maquette intérieure. Caméra USB UVC sur mini trépied, PC Windows Ryzen 5600X RTX 3060 Ti 32 Go existant puis option kit Jetson Orin Nano Super. Aucun actionneur. Budget plafond hypothétique 1000 CAD. Plans fonctionnel et physique Mermaid, alimentation, stockage, vérifications avant achat, nomenclature avec plafonds proposés sans prix inventé, montage sans impression 3D, réception testable et risques. 800 mots maximum. Aucun identifiant personnel.'
 '01' = 'Vision classique. Gradients spatiaux et variation temporelle de luminosité sur texture synthétique immobile dont seul éclairage varie. Expérience NumPy, graphique, limites de interprétation du mouvement apparent.'
 '02' = 'CNN. Compare convolution dense et séparable en profondeur pour textures synthétiques. PyTorch, calcul des paramètres et MAC, vérifier et visualiser les activations. Référence MobileNet.'
 '03' = 'Vision Transformers. Comparer VideoMAE et V-JEPA 2 en théorie avec liens arxiv 2203.12602 et 2506.09985. Démo PyTorch autonome du masquage par tubes sur vidéo synthétique de couleurs. Limites.'
 '04' = 'Embedded ML. Quantification symétrique int8, pruning et distillation sur petits tenseurs synthétiques PyTorch. Comparer erreur, stockage théorique et mesures CPU reproductibles. Expliquer absence de gain garanti.'
 'park' = 'Simulation 3D Webots. Deux caméras fixes 640x360, bus et voiture jouets, 3 éclairages, chacun 160 images à 20 Hz. Propose un protocole de vérification de cohérence visuelle et temporelle des exports. Markdown français, 250 mots maximum.'
 'science' = 'Recherche scientifique. Note Markdown en français, 300 mots maximum. Nuance le lien entre apprentissage supervisé, auto-supervisé et RL pour comprendre des vidéos civiles de jouets. Compare les objectifs VideoMAE et V-JEPA 2, limites, références https://arxiv.org/abs/2203.12602 et https://arxiv.org/abs/2506.09985.'
}
$run = Join-Path $PSScriptRoot "../temp/opus/$([guid]::NewGuid().ToString('N'))"
New-Item -ItemType Directory -Path $run -Force | Out-Null
Write-Output $run
$Tasks | Sort-Object -Unique | ForEach-Object -Parallel {
    $ErrorActionPreference = 'Stop'
    $id = $_
    $jobs = $using:missions
    $dir = Join-Path $using:run $id
    New-Item -ItemType Directory -Path $dir | Out-Null
    Set-Location -LiteralPath $dir
    $brief = $jobs[$id]
    if ($id -match '^0') {
        $brief += ' Écris le notebook Google Colab français intermédiaire, prêt à exécuter sur CPU. Réponds uniquement en JSON valide {"cells":[{"type":"markdown","source":"..."},{"type":"code","source":"..."}]}. 6 à 9 cellules, 4500 caractères environ. Inclure une formule, du code autonome déterministe sans réseau ni installation, une vérification assert, une observation à interpréter et les sources. Pas de résultats inventés.'
    }
    $brief += ' Étude pédagogique civile uniquement. Exclure toute poursuite, tout guidage et tout armement. Aucun outil.'
    $brief | Set-Content prompt.txt -Encoding utf8NoBOM
    Write-Output "Opus start $id"
    $raw = $brief | claude -p --model claude-opus-5-6 --safe-mode --tools '' --no-chrome --strict-mcp-config --no-session-persistence --output-format json 2>stderr.log
    $raw | Set-Content response.json -Encoding utf8NoBOM
    $reply = $raw | ConvertFrom-Json
    if ($reply.is_error -or !$reply.result -or !$reply.modelUsage.'claude-opus-5-6') { throw "Check $dir/response.json" }
    $reply.result | Set-Content result.txt -Encoding utf8NoBOM
    Write-Output "Opus done $id"
} -ThrottleLimit $Parallelism
