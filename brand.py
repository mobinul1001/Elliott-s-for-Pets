B='Elliott’s for Pets'
NAPV=f'<address class="nap"><strong>{B}</strong><br>6744 Brockton Ave, Riverside, CA 92506<br>Phone: <a href="tel:+19512222137">(951) 222-2137</a><br>Fax: (951) 222-2068</address>'
H1={'contact':f'Contact {B}','privacy-policy':f'Privacy Policy for {B}','terms':f'Terms and Conditions for {B}','disclaimer':f'Disclaimer from {B}','accessibility':f'Accessibility at {B}','index':f'{B}: Riverside’s pet store','dogs-cats':f'Dog and cat food at {B}, Riverside','fish-aquariums':f'Fish and aquariums at {B}, Riverside','reptiles':f'Reptiles and amphibians at {B}, Riverside','small-pets':f'Small pets at {B}, Riverside','birds':f'Pet birds and bird supplies at {B}','live-feeders':f'Live feeders at {B}, Riverside','care-guides':f'Pet care guides from {B}','about':f'About {B} in Riverside','visit':f'Visit {B} in Riverside'}
H2={'Five little worlds under one roof':f'Five little worlds at {B}','>Live feeders</h2>':f'>Live feeders at {B}</h2>','Live feeders for your reptiles and fish':f'Live feeders at {B}','>Visit the shop</h2>':f'>Visit {B}</h2>','Independent, local and still here':f'{B}: independent and local','What neighbors mention most':f'What neighbors say about {B}','Care guides from the shop floor':f'Care guides from {B}','>Common questions</h2>':f'>Questions about {B}</h2>','What you can expect':f'What to expect at {B}','Inside the shop':f'Inside {B}','Come say hello to the animals':f'Come say hello at {B}'}
def brandify(f,body):
    k=f[:-5]
    h=H1.get(k)
    body=re.sub(r'<h1>(.*?)</h1>',lambda m:f'<h1>{h or m[1]+": advice from "+B}</h1>',body,count=1)
    for a,b in H2.items():
        if k=='index' and a in ('>Live feeders</h2>','What neighbors mention most','Care guides from the shop floor'): continue
        body=body.replace(a,b)
    body=body.replace('Full line pet supplies for fish, birds, reptiles, small pets, dogs and cats. A neighborhood shop for more than 40 years.',f'{B} has full line pet supplies for fish, birds, reptiles, small pets, dogs and cats, and has been a neighborhood shop for more than 40 years.')
    body=re.sub(r'(<section class="top[^>]*><div class="wrap"><div><h1>.*?</h1><p class="lead">)(.*?)</p>',lambda m:f'{m[1]}{m[2]} Find {B} at 6744 Brockton Ave, Riverside.</p>',body)
    body=re.sub(r'<p class="addr">.*?</p>',NAPV,body)
    return body
