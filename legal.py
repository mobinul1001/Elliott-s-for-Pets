DATE='December 25, 2026'
def doc(h1,lead,parts,dated=True,updated=None):
    return f'<article class="pad"><div class="wrap narrow"><h1>{h1}</h1><p class="lead">{lead}</p>'+(f'<p class="small">Effective date: {DATE}. Last updated: {updated or DATE}.</p>' if dated else '')+''.join(f'<h2 class="h-sm">{h}</h2>{p}' for h,p in parts)+'</div></article>'
def p(*t): return ''.join(f'<p class="lp">{x}</p>' for x in t)
def ul(*t): return '<ul class="lu">'+''.join(f'<li>{x}</li>' for x in t)+'</ul>'
REACH=p(f'Call us at <a href="{TEL}">(951) 222-2137</a>, or visit or write to us:')+NAPV
page('privacy-policy.html','Privacy Policy | Elliott’s for Pets','How the Elliott’s for Pets website handles information and cookies.',doc('Privacy Policy for Elliott’s for Pets','This policy explains what happens to information when you use this website.',[
 ('Information you give us',p('This website has no accounts, contact forms, online checkout or newsletter sign-up, so it does not ask you to type in personal information. If you call or visit the shop, what you share is used to answer your question or help with your purchase.')),
 ('Information collected automatically',p('Our website host may record standard technical details, such as your IP address, browser type, pages requested and the time of the visit, to keep the site running and secure.')),
 ('Cookies and analytics',p('We use Microsoft Clarity to see how visitors use this website, so we can improve it. Clarity records information such as clicks, scrolling, mouse movement, pages viewed, device and browser type and approximate location, and can replay a visit as a recording or show it in a heatmap. It uses cookies and similar technologies. Microsoft receives this information and may also use it for its own purposes, including advertising. By using this website, you agree that we and Microsoft can collect and use this data.')+p('Read the <a href="https://privacy.microsoft.com/privacystatement" target="_blank" rel="noopener">Microsoft Privacy Statement</a> for more.')),
 ('Services from other companies',p('Some parts of the site are provided by others, who may receive your IP address and may set cookies under their own policies:')+ul('Google Fonts, which supplies the lettering on each page','Google Maps, which shows the map on our Visit and Contact pages','Google Maps directions and Instagram, when you follow a link to them')+p('You can read <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google’s Privacy Policy</a>.')),
 ('Sharing and selling',p('We do not sell personal information. Information collected by Microsoft Clarity is shared with Microsoft as described above. Information may also be disclosed when the law requires it.')),
 ('Do Not Track',p('This website works the same way whether or not your browser sends a Do Not Track signal. Microsoft and the other companies listed here follow their own practices.')),
 ('Children',p('This website is not directed to children under 13 and does not knowingly collect their personal information.')),
 ('Your choices',p('You can block or delete cookies in your browser settings. To ask what information we hold about you, or to have it corrected or deleted, contact us.')),
 ('Changes to this policy',p('We will post any change on this page and update the date at the top.')),
 ('Contact us',REACH)],updated='December 27, 2026'))
page('terms.html','Terms and Conditions | Elliott’s for Pets','Terms for using the Elliott’s for Pets website.',doc('Terms and Conditions for Elliott’s for Pets','These terms apply when you use this website. If you do not agree with them, please do not use the site.',[
 ('About this website',p('This website gives general information about our shop. It does not sell products online, take orders or reserve animals.')),
 ('Products, animals and stock',p('Listings and care tables are for information. They are not an offer to sell and do not show what is in stock. Availability and prices can change. Please call before you visit.')),
 ('Purchases in the shop',p('Purchases, returns and any live animal guarantee are covered by the policy given to you in the shop. Ask a member of staff before you buy.')),
 ('Care information',p('Care guides are general and do not replace advice from a veterinarian. See our <a href="disclaimer.html">Disclaimer</a>.')),
 ('Our content',p('The text, design and drawings on this site belong to Elliott’s for Pets or are used with permission. Please ask before copying them. Other company and product names belong to their owners.')),
 ('Links to other websites',p('We are not responsible for the content or practices of websites we link to.')),
 ('Limits of responsibility',p('The site is provided as it is. We try to keep it accurate but cannot promise that it is free of errors or always available. To the extent the law allows, we are not liable for loss that results from relying on it.')),
 ('Governing law',p('California law applies to these terms.')),
 ('Changes',p('We may update these terms. The date at the top shows the latest version.')),
 ('Contact us',REACH)]))
page('disclaimer.html','Disclaimer | Elliott’s for Pets','Pet care information on this website is general and is not veterinary advice.',doc('Disclaimer from Elliott’s for Pets','Please read this before relying on anything on this website.',[
 ('Not veterinary advice',p('Care guides, tables, checklists and tools give general information. Every animal is different. If your pet is ill, injured or has eaten something harmful, contact a veterinarian right away.')),
 ('Tools and estimates',p('The pet finder is a starting point for a conversation. The tank calculator gives an estimate of volume and water weight from the numbers you enter. Check your stand and floor separately.')),
 ('Check local rules',p('Rules about keeping some animals vary by place. Check what applies where you live before bringing one home.')),
 ('Contact us',REACH)]))
page('accessibility.html','Accessibility | Elliott’s for Pets','Accessibility of the Elliott’s for Pets website and how to get help.',doc('Accessibility at Elliott’s for Pets','We want everyone to be able to use this website and visit the shop.',[
 ('What the site does',ul('Works on phones, tablets and computers','Shows a clear outline when you move with the keyboard','Reduces animation when your device asks for less motion','Gives drawings and controls text labels')),
 ('Known limits',p('The site has not yet had a full accessibility audit. The aquarium animation is decorative and needs a pointer to drop food. The embedded map is provided by Google.')),
 ('Need help?',p('If something is hard to use, tell us and we will give you the information another way.')+REACH)]))
page('contact.html','Contact Elliott’s for Pets | Phone, Address and Hours','Call Elliott’s for Pets at (951) 222-2137 or visit 6744 Brockton Ave, Riverside, CA 92506.',
 f'<section class="pad"><div class="wrap"><h1>Contact Elliott’s for Pets</h1><p class="lead">The quickest way to reach us is by phone. Ask about stock, care questions or a school tour.</p><div class="two ct"><div>{NAPV}{btns}{status}{hrs}<p class="small"><a href="https://www.instagram.com/elliottsforpets/" target="_blank" rel="noopener">Find us on Instagram</a></p></div>{mapf}</div></div></section>')
