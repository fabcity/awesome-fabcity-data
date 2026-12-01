# Your city's data for the Fab City Index

En español: [para-ciudades.md](para-ciudades.md).

In 2014 the mayor of Barcelona challenged cities to produce almost everything they consume by 2054. Fab City is the network of cities and regions that took up the challenge. A city joins by taking the Fab City pledge, its commitment to work toward that goal. The Fab City Index lets it see how far it has come.

Most of what a city uses today is made somewhere else. Food, energy, clothes and building materials arrive from outside, and what is left over leaves as waste. We call this Products In, Trash Out, or PITO. The model we work toward is Data In, Data Out, or DIDO. In DIDO a city makes most of what it consumes close to where it is consumed. What travels between cities is mostly knowledge, the designs and code to make things. The Index reads where your city stands between the two, and how it moves from one year to the next.

The Index reads each city against its own pledge. The only ranking is of the data each place has shared.

To read a city we need figures from the city itself. We ask every Fab City place for the same fourteen readings, each one a thing the Index measures in a city. We ask for 2023, 2024 and 2025 where they exist. You can send them all from one page, [index.fab.city/operate/city-data](https://index.fab.city/operate/city-data). Pick your city there. If your city is not on the list, write to Fab City Science at science@fab.city.

Any Fab City place can take part. The Fab City team is the people at Fab City who check the figures and follow up with cities. In most places two people carry the work. The Fab City lead coordinates the local group of labs and partners that took the pledge with the city. The city representative took it on the city's behalf and can open its records.

## What we ask, and who usually holds it

Many of these figures already exist in some office of the city or the region, counted for another reason. The last column says where we would look first. Several readings mention labs. A fab lab is a workshop open to its community, where people make things with computer-controlled machines such as 3D printers and laser cutters.

| | What we ask | Usually held by |
|---|---|---|
| R1 | How many tonnes of waste the city generated each year, and what share of it was collected separately for recycling or composting. | The city's waste department |
| R2 | How much energy the city used each year, in megawatt-hours, and what share of it was produced inside the city or its region. | The city's energy office, or the regional energy balance |
| R3 | How many tonnes of food came into the city through its wholesale markets in a year, and what share of it came from the region. | The wholesale market operator, or the regional agriculture office |
| R4 | How many tonnes of material the region uses per person each year, counted as what it extracts plus what it brings in, minus what it sends out. | The regional statistics office |
| R5 | What the region buys from outside and sells outside each year, sorted into finished goods, materials and parts, equipment, and knowledge and services, by value and by weight where it is counted. | The regional statistics office, or customs |
| R6 | How many businesses are registered in the city under each activity code, the code a statistics office gives each business for what it does, at the most detailed level published. | The business register, or the statistics office |
| R7 | How many repair businesses and repair events the city has each year, and how many tonnes its reuse centres take in. | The city's environment department, the labs and the repair cafés |
| R8 | How many fab labs and open workshops the city has, how many machines they have in use, and how many of those machines were built in a lab. | The Fab City lead and the lab network |
| R9 | How much the city spent on purchases and contracts each year, and what share of it went to suppliers based in the city and in the region. | The city's procurement office, or its contracts register |
| R10 | A short questionnaire on what your city can decide for itself, such as the taxes it can set, the land it owns, the utilities it runs and the rules for its own purchasing. | The city representative |
| R11 | How many households use food aid, go without reliable water or energy, or spend too much of their income on housing, how many people live below the poverty line, and what it costs to rent workshop space, by district where you have it. | The city's social services, the statistics office, or the economic development office |
| R12 | How much of the city is built on land that floods, how much wetland has been lost, and how much ground has been sealed where rain soaks down to refill the water underground. | We work this one out from open maps, and the city confirms which flood and groundwater maps it uses |
| R13 | How many tonnes of material come into the city each year, by kind where you have it, from the city's material account or from the freight that arrives by road, rail, sea and air. | The city's environment or planning department, or the port and logistics authorities |
| R14 | What goods your city bought from or sold to other Fab City member cities, and which things made locally were built from a design that came from another member city. | The Fab City lead and the lab network |

R3, R8, R10, R11, R12 and R14 ask only for the latest year you have.

It is a lot to ask, and a partial answer is still useful. "We looked and nobody counts this" is an answer too. It shows us where the gaps are. The form has a box for it.

## What you can do on the page

For each reading, the page first shows what the registry already holds for your city. The registry is the open list on GitHub where the Index keeps every source and every figure it reads, [fabcity/awesome-fabcity-data](https://github.com/fabcity/awesome-fabcity-data). A source there is a dataset or a report someone publishes, with its link. On the page you can do four things.

1. Review what we already hold. Each source the registry has for your city carries a "Review it" button. A review says whether the source holds figures for your city and whether its terms let us use them.
2. Add a source. If you know where a figure is published, give us the link. It goes into the registry as a source to check.
3. Send a figure. A short form asks for the year, the value and its unit, where the figure comes from and its terms of use, your name and role, and whether we may publish it. If your city does not hold the figure, tick the box that says so and leave the value empty. For a reading your city does not hold, give the latest year you looked.
4. Look for it with an AI agent. The page gives you a prompt written for your city and that reading, ready to paste into an AI assistant that can search the web. It asks the agent to find a source, read its terms on the publisher's own page, check that it holds figures for your city, and show you the evidence. The agent files nothing. You read what it found, and if it holds up you add it as a source in your own name.

## What happens to a figure

When you say we may publish a figure, the Fab City team copies it to the registry, usually within a few days. There it is marked as sent (the registry calls it a `candidate`). Then the Fab City team checks it. The unit and the years have to match what we asked, and the source has to support the number, with its terms written down. A figure that passes is marked as checked (`live` in the registry), with who checked it and when. If something does not match, the Fab City team follows up with you. Until it is fixed, the figure comes off the public record.

Each year goes in as its own figure. A reading with two parts, like the tonnes and the share in R1, goes as two figures, each with its own unit. A figure by district goes as one per district, with the district named. R5, R6 and R13 come as tables, one figure per row, with the row named in breakdown (the kind of goods, the activity code, the kind of material). For a long table, send us the CSV by email and we load it for you. Keep all the years of a series on the same boundary. If 2023 counts the city and 2025 counts the metropolitan area, the change between them tells us nothing.

## May we publish it?

The person who sends a figure decides whether we may publish it. When the figure comes from the city's own records, check with the city representative before you say yes. The form has three answers. Only "yes" sends the figure to the public record. With "no" it stays with us. An "ask" means you still have to check, and the figure stays with us until you send it again with a yes.

The number of a figure we may not publish never leaves our own table. The registry records only that the city holds it. The page shows that reading as "held by the city", with no number.

For a figure, your name stays with us as well. The public record carries only your role, such as "energy officer". A source you add or a review you write is public. The site files it on GitHub as an issue, a public page anyone can read, with your name and your organisation in it, even if you have no GitHub account. Please do not write an email address or a phone number in any field of the form. A figure that carries one is held back, so contact details never reach the public record.

## Sources that are not open

The registry lists open sources, meaning data that anyone may reuse and share, under a licence such as Creative Commons Attribution. Many city figures come from a statistics office or a utility whose terms are not open, yet allow the figure to be quoted with its source. We can use those. The figure is shown with its source named and its terms beside it. The source goes into the registry marked as a cited figure. In the form, write the terms as the publisher states them, for example "© Statistics office, reuse with attribution".

## Seeing where your city stands

Each reading on the page shows one of seven states, in words.

- "not looked for yet" means nothing has been sent and the registry holds nothing for it.
- "in the registry, to review" means the registry holds a source for your city that nobody has yet checked for this reading.
- "source sent" means someone added a source for this reading and your city.
- "figure sent" means a figure arrived with permission to publish and is waiting for the Fab City team's check.
- "held by the city" means a figure exists and the city has not released it.
- "not held anywhere" means the city told us that nobody counts it.
- "checked" means the Fab City team checked the figure, or someone reviewed a source for this reading and found it usable.

## Uqbar

Uqbar is a city we invented, named after the country Jorge Luis Borges made up in one of his stories. Every figure for it is made up, and so are the offices and sources behind them. We ran it through the whole path before asking any real city. Its page shows every state a figure can be in. Open [index.fab.city/operate/city-data?place=uqbar](https://index.fab.city/operate/city-data?place=uqbar) to see a city with most of its readings answered. Uqbar never counts in anything the Index says about real places.
