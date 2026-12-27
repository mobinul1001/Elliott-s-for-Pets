# keyword focused copy, applied to every finished page
B_='Elliott’s for Pets'
H1X={'index':f'{B_}: your pet store in Riverside, California','dogs-cats':f'Dog and cat food and supplies in Riverside, CA','fish-aquariums':'Fish and aquarium store in Riverside, CA','birds':'Pet birds and bird supplies in Riverside, CA','reptiles':'Reptile and amphibian store in Riverside, CA','small-pets':'Small pets and supplies in Riverside, CA','live-feeders':'Live feeder insects and rodents in Riverside, CA','care-guides':'Pet care guides from our Riverside, CA pet store','about':'An independent pet store in Riverside County, California','visit':'Visit our Riverside, CA pet store','contact':f'Contact {B_} in Riverside, CA'}
H2X={'index':{f'What’s in the shop at {B_}':f'Pet supplies in Riverside: what’s in our shop',f'Five little worlds at {B_}':'Fish, birds, reptiles and pets, all under one roof','Which pet fits your home?':'Which pet fits your Riverside home?','Live feeders':'Live feeders in Riverside, CA',f'{B_}: independent and local':'An independent Riverside pet store for more than 40 years','What neighbors mention most':'What Riverside pet owners mention most','Care guides from the shop floor':'Pet care guides from our shop floor',f'Visit {B_}':f'Visit {B_} on Brockton Avenue',f'Common questions about {B_}':f'Riverside pet store questions, answered'},
 'dogs-cats':{'What to shop for':'Dog and cat food, treats and supplies to shop'},'fish-aquariums':{'In the fish room':'Freshwater and saltwater fish in Riverside','Popular fish and what they need':'Popular aquarium fish and what they need','Tank size calculator':'Aquarium tank size calculator'},
 'birds':{'Bird supplies to shop for':'Bird cages, food and toys in Riverside'},'reptiles':{'What we help with':'Reptile supplies and advice in Riverside'},'small-pets':{'Meet the small pets':'Guinea pigs, hamsters, rats and mice'}}
LEADX={'dogs-cats':'Shop dog and cat food, treats and everyday supplies, including Fromm and NutriSource, with people who take the time to talk it through.',
'fish-aquariums':'Freshwater and saltwater fish, African and South American cichlids, tanks, filters and aquarium supplies.',
'birds':'Pet birds, cages, bird food, perches and toys, with friendly help setting up a good home.',
'reptiles':'Geckos, snakes, frogs and more, with enclosures, heat, lighting and live feeders in one place.',
'small-pets':'Guinea pigs, hamsters, rats and mice, plus the bedding, food and homes they need.',
'about':'Locally run on Brockton Avenue for more than 40 years, by people who like talking about animals.'}
def recopy(k,body):
    if k in H1X: body,n=re.subn(r'<h1>.*?</h1>',lambda m:f'<h1>{H1X[k]}</h1>',body,count=1); assert n==1,k
    for a,b in H2X.get(k,{}).items():
        body,n=re.subn(r'(<h2[^>]*>)'+re.escape(a)+'</h2>',lambda m:m[1]+b+'</h2>',body); assert n,(k,a)
    if k in LEADX:
        body,n=re.subn(r'(<section class="top[^>]*><div class="wrap"><div><h1>.*?</h1><p class="lead">).*?</p>',lambda m:m[1]+LEADX[k]+f' Visit {B_} at 6744 Brockton Ave in Riverside County.</p>',body,count=1); assert n==1,k
    if k=='index':
        a=f'{B_} has full line pet supplies for fish, birds, reptiles, small pets, dogs and cats, and has been a neighborhood shop for more than 40 years.'
        assert a in body
        body=body.replace(a,'Full line pet supplies, fish, birds, reptiles, small pets and live feeders on Brockton Avenue. Proudly local in Riverside County and the Inland Empire for more than 40 years.')
    return body
MT={'index':('Pet Store in Riverside, CA | Elliott’s for Pets','Elliott’s for Pets is a pet store in Riverside, California with fish, birds, reptiles, small pets, live feeders and supplies. Call (951) 222-2137.'),
'dogs-cats':('Dog and Cat Food in Riverside, CA | Elliott’s for Pets','Dog and cat food, treats and supplies in Riverside, CA, including Fromm and NutriSource. Visit Elliott’s for Pets on Brockton Ave.'),
'fish-aquariums':('Fish Store in Riverside, CA | Elliott’s for Pets','Freshwater and saltwater fish, cichlids, tanks and aquarium supplies at our fish store in Riverside, CA. Try the tank size calculator.'),
'birds':('Bird Store in Riverside, CA | Elliott’s for Pets','Pet birds, bird cages, food, perches and toys at our bird store in Riverside, CA. Call Elliott’s for Pets to ask which birds are in today.'),
'reptiles':('Reptile Store in Riverside, CA | Elliott’s for Pets','Reptiles, amphibians, enclosures, heat, lighting and live feeders at our reptile store in Riverside, CA. Call to check what is in stock.'),
'small-pets':('Small Pets in Riverside, CA | Elliott’s for Pets','Guinea pigs, hamsters, rats and mice for sale in Riverside, CA, with bedding, food and cages. Read care basics before you choose.'),
'live-feeders':('Live Feeders in Riverside, CA | Elliott’s for Pets','Crickets, dubia roaches, mealworms, hornworms, worms and feeder rodents in Riverside, CA. Call (951) 222-2137 to check today’s stock.'),
'about':('About Our Riverside Pet Store | Elliott’s for Pets','Elliott’s for Pets is an independent pet store in Riverside County, California, serving Inland Empire pet owners for more than 40 years.'),
'visit':('Pet Store Hours and Directions, Riverside, CA | Elliott’s','Find Elliott’s for Pets at 6744 Brockton Ave, Riverside, CA 92506. Opening hours, directions and common questions about our pet store.')}
