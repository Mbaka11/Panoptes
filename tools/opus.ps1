#Requires -Version 7.2
param(
 [ValidateSet('01','02','03','04','park','science','environment','architecture','dashboard','visual','observatory','lighting','stream','stream_tests','studio_model','studio_qa','studio_spec','studio_bom')]
 [string[]]$Tasks = @('01','02','03','04','park','science'),
 [ValidateRange(1,6)][int]$Parallelism = 3,
 [ValidateSet('medium','high')][string]$Effort = 'medium'
)
$ErrorActionPreference = 'Stop'
$missions = @{
 'studio_model' = 'Return raw English Python source only for a minimal static tabletop shape classifier. Only Pillow and stdlib. Class ShapeModel(path) loads zip with manifest.csv path,label,split,pose_id,light,color,x,y,yaw,scale, uses train split only (315 jpeg images 320x240 showing one cube cylinder or sphere on fixed background), learns simple compact grayscale gradient descriptors, nearest neighbors. predict(self,image) receives PIL RGB only returns class string. Deterministic. No network, no file writes, no tracking, no positions. Under 65 lines.'
 'studio_qa' = 'Design 5 concise acceptance tests for a static synthetic Webots studio. Fixed 320x240 RGB camera classifies one isolated shape among cube, sphere, cylinder. Same pose rendered with 3 different shapes. Existing synthetic train manifest of 105 shared poses. Independent randomized trials. Explain leakage and what failure would invalidate the run. English under 180 words.'
 'studio_spec' = 'Draft concise English engineering requirements for a reproducible offline Webots 3D static visual inspection lab, desktop proof of concept. Classify one of cube, sphere, cylinder from one RGB frame, compare with simulator truth in separate evaluator. Include acceptance criteria, limits and evidence. Classroom labs optional. No custom hardware required. No results invented. 200 words max.'
 'studio_bom' = 'Write a compact English inspection checklist for a fixed USB webcam on a desktop tripod and passive gray card holder. This is a future optional physical comparison for static shape classification. Include measurable compatibility checks before ordering, no specific part selections, no purchases or custom circuit needed. 140 words max.'
 'stream' = 'Write only Python source, no fences, for a StreamStats class. API: stats=StreamStats(); stats.add(sequence, now) receives integer >=0 and strictly increasing monotonic seconds. stats.report(now) returns JSON dict keys frames (unique deliveries), duplicates, skipped (forward gaps), resets (sequence decrease counts new delivery), fps (unique intervals / elapsed from first unique to last unique), max_gap_ms (between unique deliveries), stalled (true if at least 1.0 second since last unique or no samples). Zero values for unmeasurable rates. Pure stdlib, constant memory, clear readable under 65 lines. Only diagnose camera transport.'
 'stream_tests' = 'Return only Python unittest source no fences, import StreamStats from stream_stats. API stats=StreamStats(); stats.add(sequence, now) receives integer >=0 and strictly increasing monotonic seconds. stats.report(now) returns JSON dict keys frames (unique deliveries), duplicates, skipped (forward gaps), resets (sequence decrease counts new delivery), fps (unique intervals / elapsed from first unique to last unique), max_gap_ms (between unique deliveries), stalled (true if at least 1.0 second since last unique or no samples). Zero for unmeasurable rates. Cover duplicates not refreshing stale timer, gap, restart, recovery, 20 fps. Under 55 lines.'
 'observatory' = 'Review the interaction design of a local agent monitor with a particle constellation, task inspector, chronological replay and a second layout by time. Suggest three concrete checks to keep real task records distinct from decoration and playback. English, 75 words maximum.'
 'lighting' = 'Design a concise classroom experiment on a frozen synthetic park image. Compare raw grayscale mean absolute difference and mean-normalized difference when dimming the same frame globally vs adding a local shadow. Specify a numerical control and limitations. No object localization. 110 words maximum.'
 'visual' = 'Create an inline SVG icon for a polished agent network dashboard brand. A geometric orbital eye with a central iris, white and electric lavender on transparent background, legible at 36px, viewBox 0 0 40 40. Use only svg, circle, path, ellipse; no scripts, no external resources. Return just SVG.'
 'dashboard' = 'Propose a simple English UI layout for a local agent monitor showing the coordinator and parallel Opus assignments with animated directional arrows and brief/result previews. Cover idle and failed states, accessible motion, and private data. 120 words maximum.'
 'environment' = 'Write in English Markdown an acceptance protocol for the civilian virtual test bench of Panoptes. Webots R2027a, park, toy bus and car, two fixed 640x360 cameras at 20 Hz, 160 images, three ambiences day gold fog. Proposal for a monochrome diagnostic mode and mean brightness measurement on a fixed camera, with the simulation reference hidden from image analysis. Concrete tests of view synchronization, ambience change, pause and resume, limits for moving to a webcam. 450 words maximum, no invented results.'
 'architecture' = 'Write a build specification in English for a standalone fixed desktop station that measures brightness on an indoor scale model. USB UVC camera on a mini tripod, existing Windows PC with Ryzen 5600X RTX 3060 Ti 32 GB, then optional Jetson Orin Nano Super kit. No actuators. Hypothetical budget cap 1000 CAD. Functional and physical Mermaid diagrams, power supply, storage, pre-purchase checks, bill of materials with proposed caps and no invented prices, assembly without 3D printing, testable acceptance and risks. 800 words maximum. No personal identifiers.'
 '01' = 'Classical vision. Spatial gradients and temporal brightness variation on a stationary synthetic texture where only the lighting varies. NumPy experiment, plot, limits of interpreting apparent motion.'
 '02' = 'CNN. Compare dense and depthwise separable convolution for synthetic textures. PyTorch, parameter and MAC calculations, check and visualize the activations. MobileNet reference.'
 '03' = 'Vision Transformers. Compare VideoMAE and V-JEPA 2 in theory with arxiv links 2203.12602 and 2506.09985. Standalone PyTorch demo of tube masking on a synthetic color video. Limits.'
 '04' = 'Embedded ML. Symmetric int8 quantization, pruning and distillation on small synthetic PyTorch tensors. Compare error, theoretical storage and reproducible CPU measurements. Explain why gains are not guaranteed.'
 'park' = 'Webots 3D simulation. Two fixed 640x360 cameras, toy bus and car, 3 lighting conditions, each 160 images at 20 Hz. Propose a protocol for checking the visual and temporal consistency of the exports. English Markdown, 250 words maximum.'
 'science' = 'Scientific research. Markdown note in English, 300 words maximum. Give a nuanced view of the relationship between supervised learning, self-supervised learning and RL for understanding civilian videos of toys. Compare the objectives of VideoMAE and V-JEPA 2, limits, references https://arxiv.org/abs/2203.12602 and https://arxiv.org/abs/2506.09985.'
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
        $brief += ' Write the intermediate-level Google Colab notebook in English, ready to run on CPU. Reply only with valid JSON {"cells":[{"type":"markdown","source":"..."},{"type":"code","source":"..."}]}. 6 to 9 cells, about 4500 characters. Include a formula, standalone deterministic code with no network access or installation, an assert check, an observation to interpret and the sources. No invented results.'
    }
    $brief += ' Civilian educational study only. Exclude all pursuit, guidance and weaponry. No tools.'
    $brief | Set-Content prompt.txt -Encoding utf8NoBOM
    $level = $using:Effort
    $status = [ordered]@{
        Task = $id
        Effort = $level
        Started = [datetime]::UtcNow.ToString('o')
        Launcher = $PID
        State = 'Running'
    }
    $status | ConvertTo-Json | Set-Content status.json
    Write-Output "Opus start $id ($level)"
    try {
    $raw = $brief | claude -p --model claude-opus-5-6 --effort $level --safe-mode --tools '' --no-chrome --strict-mcp-config --no-session-persistence --output-format json 2>stderr.log
    $raw | Set-Content response.json -Encoding utf8NoBOM
    $reply = $raw | ConvertFrom-Json
    if (!$reply -or $reply.is_error -or !$reply.result -or !$reply.modelUsage.'claude-opus-5-6') { throw "Check $dir/response.json" }
    $reply.result | Set-Content result.txt -Encoding utf8NoBOM
    $status.State = 'Completed'
    Write-Output "Opus done $id"
    } catch {
        $status.State = 'Failed'
        throw
    } finally {
        $status.Finished = [datetime]::UtcNow.ToString('o')
        $status | ConvertTo-Json | Set-Content status.json
    }
} -ThrottleLimit $Parallelism
