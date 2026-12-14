execute as @a run scoreboard players add @s death 0
execute as @a run scoreboard players add @s kills 0
execute as @a run scoreboard players add @s points 0
time set 0

execute as @a[scores={pvp.left=1..}] run function pvp:lobby/rejoin
execute as @a[team=] run function pvp:lobby/join

execute as @e[type=player,tag=pvp.to_lobby] run function pvp:lobby/send

scoreboard players enable @a[team=lobby] queue
execute as @a[scores={queue=1..}] run function pvp:queue/toggle

bossbar set lobby players @a[team=lobby]
execute as @a[team=lobby] run title @s actionbar [{"text":"⭐ ","color":"gold","bold":true},{"score":{"name":"@s","objective":"points"},"color":"gold"},{"text":" | ","color":"gray","bold":false},{"text":"💀 ","color":"white","bold":true},{"score":{"name":"@s","objective":"death"},"color":"white"},{"text":" | ","color":"gray","bold":false},{"text":"🗡 ","color":"green"},{"score":{"name":"@s","objective":"kills"},"color":"green"}]

execute if score #state pvp.game matches 0 run function pvp:game/idle
execute if score #state pvp.game matches 1 run function pvp:game/countdown
execute if score #state pvp.game matches 2 run function pvp:game/fight
execute if score #state pvp.game matches 3 run function pvp:game/ending
