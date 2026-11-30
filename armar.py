# Arma index.html. Textos en castellano y en inglés; los pies de las capturas, acá.
import html
C=[("compu-01-el-cas","La pared del bulín: cada departamento es un objeto, y se entra tocándolo.","The clubhouse wall: each department is an object you tap to enter."),
("compu-02-calendario","El almanaque del año: reuniones, salidas y cumpleaños de cada grupo.","The year's calendar: meetings, outings and birthdays for each group."),
("compu-10-la-compra","La compra del campamento: relevar precios, elegir lo más barato, repartir entre comercios y comprar.","The camp's big shop: survey prices, pick the cheapest, split across stores and buy."),
("compu-03-gastos","Los sobres de plata de cada compra: cuánto se dio, cuánto volvió y qué tickets faltan.","Cash envelopes per purchase: given, returned and missing receipts."),
("compu-05-difusion","Los colegios de la zona en el mapa, por distancia, para salir a contar qué es el CAS.","Nearby schools on a map, by distance, to plan outreach visits."),
("compu-07-mapa-sac","El camping dibujado como mapa: entrada, base, fogón y baños.","The campsite drawn as a map: entrance, base, campfire and toilets."),
("compu-04-fogon","El guion del fogón con su planta: dónde se sienta cada grupo y qué sigue.","The campfire script with its seating plan and running order."),
("compu-06-prestamos","El equipo que se presta: prestar, devolver, arreglar y saber quién tiene qué.","Gear lending: lend, return, repair and who has what."),
("compu-08-pizza-libre","Noche de pizza libre: cada uno se cuelga su chaleco y ve sólo su puesto.","Pizza night: each volunteer picks a vest and sees only their station."),
("compu-09-casilistas","La venta de prepizzas: lo que falta, los pedidos, el día y el reparto.","A fundraising sale: checklist, orders, the day and delivery."),
("compu-11-heidi","El menú de la noche: cada acampante elige su plato, mesa por mesa.","Dinner menu: each camper picks a dish, table by table."),
("compu-12-legales","Los papeles de la asociación, de a una pregunta por vez.","The association's legal paperwork, one question at a time.")]
M=[("celular-01-grupo","La cartelera del grupo","The group's board"),
("celular-02-libro","El libro de tesorería","The treasury ledger"),
("celular-03-difusion","Contar una visita a un colegio","Logging a school visit"),
("celular-04-carpas","Revisar una carpa","Checking a tent"),
("celular-05-tortas-fritas","Los puestos que vienen","Upcoming stalls"),
("celular-06-frescos","Lo fresco, día por día","Fresh food, day by day")]
def t(es,en): return f'<span lang="es">{es}</span><span lang="en">{en}</span>'
fig="\n".join(f'<figure><a href="img/{a}.webp" target="_blank"><img src="img/{a}.webp" alt="{html.escape(es)}" loading="lazy" width="1600" height="1000"></a><figcaption>{t(es,en)}</figcaption></figure>' for a,es,en in C)
cel="\n".join(f'<figure><img src="img/{a}.webp" alt="{html.escape(es)}" loading="lazy" width="640" height="1390"><figcaption>{t(es,en)}</figcaption></figure>' for a,es,en in M)
page=open('plantilla.html').read().replace('<!--COMPU-->',fig).replace('<!--CELULAR-->',cel)
import re
page=re.sub(r'\{\{(.*?)\|\|(.*?)\}\}',lambda m:t(m.group(1),m.group(2)),page,flags=re.S)
open('index.html','w').write(page)
