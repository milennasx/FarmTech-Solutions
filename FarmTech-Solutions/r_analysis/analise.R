areas_plantadas <- c(1200, 2500, 3100, 1800)

print("Média:")
print(mean(areas_plantadas))

print("Desvio Padrão:")
print(sd(areas_plantadas))

library(jsonlite)
dados_clima <- fromJSON("https://api.open-meteo.com/v1/forecast?latitude=-8.05&longitude=-34.88&current_weather=true")

print("Clima em Recife:")
print(dados_clima$current_weather$temperature)

