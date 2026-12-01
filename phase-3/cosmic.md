# COSMIC Function Points

E — ввод, X — вывод, R — чтение, W — запись. Каждая группа в одном перемещении равна 1 CFP. Разделитель / означает отдельный процесс. q — параметры запроса; recipe — рецепт; ingredient — состав; product — справочник продуктов; menu — позиции недели; stock — остатки; package — фасовка; list — позиции покупок; need — вычисленная потребность; category — категория; msg — подтверждение/ошибка. Вычисления сами по себе не добавляют CFP. Список хранится для ручных добавлений и отметок. Для изменения меню производная потребность выводится без отдельной записи.

| UC | Функциональные перемещения | CFP |
| --- | --- | --- |
| UC01 | E:q;R:recipe;X:recipe / E:recipe,ingredient;R:product;W:recipe,ingredient;X:msg | 9 |
| UC02 | E:menu;R:recipe,menu;W:menu;X:msg | 5 |
| UC03 | E:q;R:menu,ingredient;X:need,msg | 5 |
| UC04 | E:stock;R:product,stock;W:stock;X:msg | 5 |
| UC05 | E:q;R:menu,ingredient,stock,package;W:list;X:list,msg | 8 |
| UC06 | E:menu;R:menu,ingredient;W:menu;X:need,msg | 6 |
| UC07 | E:recipe,ingredient;R:recipe,product;W:recipe,ingredient;X:msg | 7 |
| UC08 | E:menu;R:menu,ingredient;W:menu;X:need,msg / E:menu;R:menu,recipe,ingredient;W:menu;X:need,msg | 13 |
| UC09 | E:list;R:list,product;W:list;X:msg | 5 |
| UC10 | E:stock;R:stock,menu,ingredient;W:stock;X:need,msg | 7 |
| UC11 | E:q;R:list,product;X:list,category,msg | 6 |
| UC12 | E:list;R:list;W:list;X:msg | 4 |
| UC13 | E:package;R:package,menu,ingredient,stock;W:package,list;X:list,msg | 9 |
| UC14 | E:q;R:menu;X:menu,msg / E:menu;R:menu;W:menu;X:msg | 8 |

**Итого: 97 CFP.** Это предварительная модель логических перемещений, не часы. У команды нет измеренной производительности CFP/час.
