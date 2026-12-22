import os,re,json,base64,subprocess,random,html
H=os.path.expanduser;W='/private/tmp/claude-501/s/299447562246/scratchpad/web/';random.seed(7)
passage='''A. Few human activities shape the planet as profoundly as the production of food. Agriculture occupies vast areas of land and uses most of the fresh water that people withdraw from rivers and aquifers. For centuries, the main concern of farmers and governments was to raise the yield of each field so that growing populations could be fed. That goal remains important, but it is now accompanied by a second question: how can enough food be produced without damaging the natural systems on which future harvests depend?
B. The pressure begins on the farm. Where intensive cultivation continues year after year, the ground may lose its structure, and soil erosion carries the fertile upper layer away. Fertiliser helps crops to grow, yet the amount that plants do not absorb can wash into lakes and streams, causing contamination of the water. Irrigation allows crops to flourish in dry regions, but it can also lead to the depletion of groundwater and, eventually, to water scarcity in nearby towns. Deforestation adds to the problem, since forests cleared for crops or livestock no longer store carbon or provide a habitat for wildlife.
C. These changes affect the climate and living things alike. Food systems are responsible for roughly a third of the greenhouse gas emissions caused by human activity. Meat and dairy products generally have a larger environmental footprint than grains, beans and vegetables, partly because animals require land for grazing or for growing feed. As natural areas shrink, biodiversity declines. The resulting land degradation is often slow and difficult to notice, but it can take many decades to repair.
D. The journey from field to table brings further costs. A modern supply chain links growers, processors, transport companies and every retailer that sells to the public. Efficient distribution makes a wide range of products available throughout the year, although perishable goods such as fruit, fish and milk must be kept cold while they travel. Packaging protects food and extends its life, but much of it is thrown away after a single use. The pattern of consumption matters as well: what people choose to eat influences what farmers decide to grow.
E. Waste is perhaps the most striking weakness of the system. According to the Food and Agriculture Organization of the United Nations, about one third of the food produced for people is lost or wasted. In poorer countries, much of the loss occurs before food reaches the market, because storage and transport are inadequate. In wealthier ones, a large share is discarded by shops, restaurants and above all by households. A surplus that could nourish families therefore ends up in landfill, together with all the water, energy and labour used to produce it.
F. No single measure can solve these problems, but progress is possible. Sustainable farming methods, such as rotating crops and planting trees beside fields, support the conservation of soil and water. A government can offer a subsidy or another incentive to farmers who adopt such methods, while regulation can limit the most harmful practices. Food banks and similar initiatives redirect unsold food to people who need it. Public awareness also plays a part, because careful shopping and storage reduce waste at home. Together, these actions can mitigate the damage and help the food system to serve both people and nature.'''
# word | meaning | Vietnamese | example
V={'Farming and production':'''agriculture (n)|the practice of growing crops and raising animals|nông nghiệp (trồng trọt và chăn nuôi)|Agriculture provides employment for millions of rural workers.
cultivation (n)|the preparation and use of land for growing crops|việc trồng trọt, canh tác|The cultivation of rice requires large amounts of water.
livestock (n)|animals kept on a farm|vật nuôi trong trang trại (bò, lợn…)|Livestock production requires extensive grazing land.
yield (n)|the amount of a crop that is produced|sản lượng thu hoạch, năng suất|Better seeds can raise the yield of a small farm.
fertiliser (n)|a substance added to soil to help plants grow|phân bón|Excessive use of fertiliser harms rivers.
irrigation (n)|the supply of water to land through pipes or channels|việc tưới tiêu (dẫn nước vào ruộng)|Modern irrigation saves water in dry areas.
soil erosion (n)|the removal of soil by wind or water|xói mòn đất|Tree roots help to prevent soil erosion.
deforestation (n)|the clearing of large areas of forest|nạn phá rừng|Deforestation threatens many rare animals.''',
'Supply and consumption':'''supply chain (n)|all the stages that bring a product to the buyer|chuỗi cung ứng|Severe storms can interrupt the supply chain.
distribution (n)|the delivery of goods to shops and buyers|việc phân phối (đưa hàng đến nơi bán)|Poor roads make the distribution of food difficult.
consumption (n)|the use or eating of something|mức tiêu thụ (lượng ăn, dùng)|The consumption of processed food is rising.
household (n)|all the people living in one home|hộ gia đình|The average household can reduce food waste.
retailer (n)|a business that sells goods to the public|nhà bán lẻ|A retailer can sell unusual vegetables at a lower price.
packaging (n)|material used to wrap or protect goods|bao bì đóng gói|Recyclable packaging is becoming more common.
surplus (n)|an amount that is more than is needed|phần dư thừa|Farmers may sell a surplus to local schools.
perishable (adj)|likely to decay quickly|dễ hư hỏng, mau ôi thiu|Perishable goods require cold storage.''',
'Environmental impact':'''emissions (n)|gases released into the air|khí thải|Cleaner transport can lower emissions.
footprint (n)|the effect of an activity on the environment|dấu chân sinh thái (mức tác động đến môi trường)|A plant-based meal usually has a smaller footprint.
biodiversity (n)|the variety of living things in an area|đa dạng sinh học|Wetlands support a high level of biodiversity.
habitat (n)|the natural home of a plant or animal|môi trường sống tự nhiên|Road building can destroy a habitat.
contamination (n)|the process of making something dirty or harmful|sự nhiễm bẩn, ô nhiễm|Chemical waste causes the contamination of drinking water.
depletion (n)|the serious reduction of a supply|sự cạn kiệt|Overfishing leads to the depletion of fish stocks.
scarcity (n)|a situation in which there is not enough|sự khan hiếm|Water scarcity affects many dry regions.
degradation (n)|the process of becoming worse in quality|sự suy thoái (ngày càng kém đi)|Overgrazing causes land degradation.''',
'Solutions and policy':'''sustainable (adj)|able to continue without harming the future|bền vững|Sustainable fishing protects ocean resources.
conservation (n)|the protection of nature and resources|sự bảo tồn|Water conservation is essential in dry seasons.
incentive (n)|something that encourages an action|ưu đãi, động lực khuyến khích|Tax reductions provide an incentive to recycle.
regulation (n)|an official rule|quy định|Strict regulation limits dangerous chemicals.
subsidy (n)|money paid by a government to lower costs|tiền trợ cấp của chính phủ|A subsidy can make solar pumps affordable.
awareness (n)|knowledge that something exists or matters|nhận thức, sự hiểu biết về vấn đề|Campaigns raise awareness of food waste.
initiative (n)|a new plan to solve a problem|sáng kiến, kế hoạch mới|A school initiative reduces lunch waste.
mitigate (v)|to make something less harmful|làm giảm nhẹ|Planting trees helps to mitigate flood damage.'''}
NEW={l.split('|')[0]:l.split('|')[1:] for l in '''agriculture|farming: growing food and keeping animals|Many countries depend on agriculture for jobs.
cultivation|growing crops on land|New machines make cultivation faster.
livestock|animals on a farm, such as cows and pigs|Farmers need clean water for their livestock.
yield|the amount of food a farm produces|Dry weather can reduce the yield of wheat.
fertiliser|something put on soil to help plants grow|Natural fertiliser can improve poor soil.
irrigation|bringing water to farm land|Irrigation helps crops to grow in the dry season.
soil erosion|wind or water carrying soil away|Heavy rain can cause serious soil erosion.
deforestation|cutting down large areas of forest|Deforestation is a serious problem in tropical areas.
supply chain|all the steps from the farm to the buyer|A long supply chain can raise food prices.
distribution|taking goods to shops and buyers|Good roads improve the distribution of fresh food.
consumption|the amount of something people eat or use|Lower consumption of sugar improves health.
household|all the people who live in one home|Every household produces some waste.
retailer|a shop or business that sells to people|Every large retailer can help to cut food waste.
packaging|the material around a product|Plastic packaging often ends up in the sea.
surplus|extra; more than people need|A food surplus can be given to people in need.
perishable|going bad quickly|Milk and fish are perishable foods.
emissions|gases sent into the air|Factories must reduce harmful emissions.
footprint|the effect of an activity on nature|Buying local food can reduce a carbon footprint.
biodiversity|many different kinds of plants and animals|Pollution is a threat to biodiversity.
habitat|the natural home of an animal or plant|Forests are the habitat of many birds.
contamination|making water, soil or food dirty and unsafe|Food contamination can make people ill.
depletion|using up almost all of something|The depletion of forests worries scientists.
scarcity|not having enough of something|Food scarcity is common after a long drought.
degradation|becoming worse and weaker|Pollution speeds up the degradation of soil.
sustainable|good for now and also for the future|Cities need sustainable transport systems.
conservation|protecting nature|Forest conservation protects wild animals.
incentive|a reward that makes people want to do something|A lower price is an incentive to buy local food.
regulation|an official rule|A new regulation bans some farm chemicals.
subsidy|money from the government to make something cheaper|The government gives a subsidy to rice farmers.
awareness|knowing about a problem|Schools can raise awareness of pollution.
initiative|a new plan to solve a problem|A city initiative gives unsold food to charities.
mitigate|to make a problem less serious|Better planning can mitigate the effects of floods.'''.split('\n')}
info={};theory=[]
for t,rows in V.items():
    body=[]
    for r in rows.split('\n'):
        w,_,vi,e=r.split('|');base=w.split(' (')[0];m,e_two=NEW[base];info[base]=(m,vi)
        e2=re.sub(r'(?i)\b(%s\w*)'%re.escape(base),r'<b>\1</b>',e,count=1)
        e3=re.sub(r'(?i)\b(%s\w*)'%re.escape(base),r'<b>\1</b>',e_two,count=1)
        body.append(['<b>%s</b>'%w,m,vi,'<ul><li>%s</li><li>%s</li></ul>'%(e2,e3)])
    theory.append({'title':t,'blocks':[{'type':'table','headers':['Word','Meaning','Vietnamese','Examples'],'rows':body}]})
C={'Farming and production':['raise the yield|tăng năng suất','intensive cultivation|thâm canh','clear forests for livestock|phá rừng để chăn nuôi'],
'Supply and consumption':['perishable goods|hàng dễ hỏng','a wide range of products|nhiều loại sản phẩm','redirect unsold food|chuyển thực phẩm bán không hết đến nơi cần'],
'Environmental impact':['greenhouse gas emissions|khí thải nhà kính','land degradation|suy thoái đất','water scarcity|khan hiếm nước'],
'Solutions and policy':['adopt a method|áp dụng một phương pháp','offer an incentive|đưa ra ưu đãi để khuyến khích','mitigate the damage|giảm thiểu thiệt hại']}
CM={l.split('|')[0]:l.split('|')[1:] for l in '''raise the yield|grow more food on the same land|Good seeds help farmers raise the yield.|Irrigation can raise the yield of dry fields.
intensive cultivation|farming the same land heavily to get more food|Intensive cultivation can damage the soil.|Many areas depend on intensive cultivation.
clear forests for livestock|cut down trees to make space for farm animals|Some companies clear forests for livestock.|Strict laws can stop companies that clear forests for livestock.
perishable goods|products that go bad quickly|Perishable goods need to be kept cold.|Trains can carry perishable goods quickly.
a wide range of products|many different products|Supermarkets sell a wide range of products.|Local markets also offer a wide range of products.
redirect unsold food|send food that was not sold to another place|Charities redirect unsold food to poor families.|Some apps help shops redirect unsold food.
greenhouse gas emissions|gases that make the Earth warmer|Cars produce greenhouse gas emissions.|Governments aim to cut greenhouse gas emissions.
land degradation|land becoming poor and less useful|Land degradation reduces food production.|Planting trees can slow land degradation.
water scarcity|not having enough water|Water scarcity is a problem for farmers.|Climate change can increase water scarcity.
adopt a method|start to use a way of doing something|Many farmers adopt a method that saves water.|Schools can adopt a method of sorting waste.
offer an incentive|give a reward to encourage an action|Shops offer an incentive to bring reusable bags.|Governments offer an incentive to plant trees.
mitigate the damage|make the harm less serious|Quick action can mitigate the damage.|Flood walls help to mitigate the damage.'''.split('\n')}
for t in theory:
    rows=[]
    for x in C[t['title']]:
        c,vi=x.split('|');m,a,b=CM[c]
        rows.append(['<b>%s</b>'%c,m,vi,'<ul>'+''.join('<li>%s</li>'%re.sub('(?i)('+c+')',r'<b>\1</b>',e) for e in (a,b))+'</ul>'])
    t['blocks'].append({'type':'table','headers':['Collocation','Meaning','Vietnamese','Examples'],'rows':rows})
n=[0]
def num(): n[0]+=1;return n[0]
def mcq(ins,items,stage='exercise'):
    qs=[]
    for q,right,others,why in items:
        o=others.split(';');i=random.randrange(4);o.insert(i,right)
        qs.append({'number':num(),'text':q,'options':o,'answer_index':i,'explanation':why})
    return {'type':'mcq','stage':stage,'instructions':ins,'questions':qs}
def gap(ins,text,answers,why,stage='exercise'):
    qs=[]
    for i,a in enumerate(answers):
        k=num();text=text.replace('[%d]'%(i+1),'{{%d}}'%k);qs.append({'number':k,'answer':a,'explanation':why[i] if why else '%s: %s'%(info[a][0],info[a][1])})
    return {'type':'gap_fill','stage':stage,'instructions':ins,'summary_html':text,'questions':qs}
def tf(items):
    return {'type':'tfng','instructions':'Do the statements agree with the information in the passage? Choose TRUE, FALSE or NOT GIVEN.','questions':[{'number':num(),'text':a,'answer':b,'explanation':c} for a,b,c in items]}
heads=[('A second aim for food production','Paragraph A: high yields matter, but natural systems must also be protected.'),('Damage that starts in the fields','Paragraph B: the pressure begins on the farm.'),('Effects on the atmosphere and wildlife','Paragraph C: emissions and declining biodiversity.'),('Costs between the farm and the table','Paragraph D: transport, cooling and packaging.'),('Food that is never eaten','Paragraph E: loss and waste.'),('A combination of possible remedies','Paragraph F: farming methods, policy and awareness.')]
hq=mcq('Choose the best heading for each paragraph.',[('Paragraph %s'%'ABCDEF'[i],h,';'.join(random.sample([x for x,_ in heads if x!=h],3)),w) for i,(h,w) in enumerate(heads)],'reading')
g=[hq,tf([('Raising yields is no longer considered important.','FALSE','Paragraph A: that goal remains important.'),('Fertiliser that crops do not absorb can pollute water.','TRUE','Paragraph B.'),('Meat generally has a larger environmental footprint than beans.','TRUE','Paragraph C.'),('Most packaging used for food is made of plastic.','NOT GIVEN','Paragraph D mentions single use but not the material.'),('In poorer countries, much food is lost before it is sold.','TRUE','Paragraph E.'),('Regulation alone is enough to solve the problems of the food system.','FALSE','Paragraph F: no single measure can solve them.')]),
 gap('Complete the summary. Write ONE WORD from the passage in each gap.','Farming can harm the environment in several ways. Unused fertiliser may cause the [1] of water, and heavy irrigation can cause the [2] of groundwater. Clearing forests removes the [3] of many animals. Waste is another concern, since about one [4] of food produced for people is never eaten. Possible answers include government support such as a [5] and greater public [6].',['contamination','depletion','habitat','third','subsidy','awareness'],['Paragraph B','Paragraph B','Paragraph B','Paragraph E','Paragraph F','Paragraph F'],'reading')]
M=lambda w:'%s: %s (%s)'%((w,)+info[w])
g.append(mcq('Choose the correct meaning.',[('%s means:'%w,info[w][0],';'.join(info[x][0] for x in random.sample([x for x in info if x!=w],3)),M(w)) for w in ['yield','surplus','perishable','biodiversity','scarcity','incentive','subsidy','mitigate','habitat','depletion','distribution','conservation']]))
B=[('Farmers use ______ to bring water to dry fields.','irrigation','regulation;packaging;consumption'),('Heavy rain on bare slopes often causes ______.','soil erosion','conservation;distribution;surplus'),('Cattle, sheep and goats are types of ______.','livestock','fertiliser;habitat;household'),('A government may introduce a ______ to ban harmful chemicals.','regulation','footprint;yield;surplus'),('Milk and fish are ______ and must be stored carefully.','perishable','sustainable;scarce;global'),('Reducing meat ______ can lower emissions.','consumption','contamination;cultivation;awareness'),('Many cities have launched an ______ to reduce food waste.','initiative','erosion;emission;irrigation'),('Each ______ can save money by planning meals.','household','livestock;habitat;subsidy'),('______ destroys the homes of countless species.','Deforestation','Irrigation;Distribution;Packaging'),('Supermarkets and market stalls are both examples of a ______.','retailer','subsidy;habitat;yield'),('Cars, factories and farms all produce ______.','emissions','incentives;households;regulations'),('A ______ method protects resources for later generations.','sustainable','perishable;intensive;wasteful')]
g.append(mcq('Choose the best word.',[(q,a,o,M(a if a in info else a.lower())) for q,a,o in B]))
g.append(mcq('Choose the word that completes the collocation.',[(q,a,o,'%s: %s'%(p,v)) for q,a,o,p,v in [('______ cultivation','intensive','heavy-handed;thick;deep-seated','intensive cultivation','thâm canh'),('______ the yield of a field','raise','grow up;lift up;rise','raise the yield','tăng năng suất'),('greenhouse gas ______','emissions','productions;exits;leavings','greenhouse gas emissions','khí thải nhà kính'),('water ______','scarcity','absence;rarity;shortness','water scarcity','khan hiếm nước'),('a wide ______ of products','range','row;rank;chain','a wide range of','nhiều loại'),('______ a method','adopt','adapt to;accept in;attach','adopt a method','áp dụng phương pháp'),('______ an incentive','offer','do;tell;say','offer an incentive','đưa ra khuyến khích'),('______ the damage','mitigate','decline;descend;decrease in','mitigate the damage','giảm thiểu thiệt hại'),('supply ______','chain','circle;string;rope','supply chain','chuỗi cung ứng'),('public ______','awareness','knowing;noticing;attention of','public awareness','nhận thức cộng đồng')]]))
g.append(mcq('Choose the correct word form.',[('The region has a long history of ______.','agriculture','agricultural;agriculturally;agriculturalist','a noun is needed after "of"'),('______ policies help to protect rural areas.','Agricultural','Agriculture;Agriculturally;Agriculturalists','an adjective before the noun "policies"'),('Farms should be managed ______.','sustainably','sustainable;sustainability;sustain','an adverb after the verb'),('The ______ of wild areas requires public support.','conservation','conserve;conservative;conservatively','a noun after "The"'),('Factories must not ______ rivers.','contaminate','contamination;contaminated;contaminating','a base verb after "must not"'),('Households ______ large amounts of energy.','consume','consumption;consumer;consumable','a verb is needed'),('Water is becoming ______ in many areas.','scarce','scarcity;scarcely;scarceness','an adjective after "becoming"'),('New rules ______ the use of chemicals.','regulate','regulation;regulatory;regulator','a verb is needed'),('Goods are ______ to shops by road.','distributed','distribution;distributive;distributor','a past participle in the passive'),('Fertile land is highly ______.','productive','produce;production;productivity','an adjective after "highly"')]))
g.append(gap('Complete the passage. Use each word once: sustainable, emissions, packaging, deforestation, surplus, yield, livestock, footprint, initiative, fertiliser.','A [1] food system must meet present needs without harming the future. Farmers can protect their [2] by caring for the soil and applying only as much [3] as crops require. Keeping fewer [4] on damaged land gives vegetation time to recover, while an end to [5] preserves forests. Transport firms can cut [6], and shops can use less [7]. Where there is a [8] of fresh food, a local [9] can pass it to people in need. Each of these steps reduces the environmental [10] of a meal.',['sustainable','yield','fertiliser','livestock','deforestation','emissions','packaging','surplus','initiative','footprint'],None))
g.append(mcq('Choose the sentence with the same meaning.',[('Deforestation leads to a loss of biodiversity.','Fewer kinds of living things survive when forests are cleared.','Forests are cleared because there are few living things.;Biodiversity causes the clearing of forests.;Forests grow again when living things disappear.','leads to = causes'),('Water is scarce in the region.','The region does not have enough water.','The region has a water surplus.;The water in the region is dirty.;The region sends water elsewhere.','scarce = not enough'),('A subsidy encourages farmers to save water.','Government money gives farmers a reason to use less water.','Farmers pay a fine for saving water.;Farmers receive water instead of money.;A rule forbids farmers to use water.','subsidy = government money'),('Much household food is discarded.','Homes throw away a large amount of food.','Homes buy very little food.;Homes store food for a long time.;Shops give homes free food.','discard = throw away'),('Regulation can mitigate pollution.','Official rules can make pollution less serious.','Official rules always increase pollution.;Pollution can remove official rules.;Rules can measure pollution only.','mitigate = make less serious'),('Perishable products require rapid distribution.','Goods that decay easily must be delivered quickly.','Goods that last for years must be sold slowly.;Fresh goods do not need transport.;Delivery makes products decay.','perishable = decays easily')]))
write=[('irrigation / save / water','Modern irrigation systems save water.'),('deforestation / destroy / habitat','Deforestation destroys the habitat of many species.'),('retailers / reduce / packaging','Retailers can reduce unnecessary packaging.'),('households / waste / perishable food','Many households waste perishable food.'),('governments / offer / incentive','Governments often offer an incentive to sustainable farms.'),('livestock / produce / emissions','Livestock farming produces considerable emissions.'),('public awareness / increase','Public awareness of food waste is increasing.'),('conservation / protect / biodiversity','Conservation projects protect biodiversity.')]
paras=[p for p in passage.split('\n')]
data={'lesson_title':'Food and the Environment','lesson_subtitle':'Thực phẩm và Môi trường','file_slug':'food_env','skills':[
 {'skill_label':'Vocabulary','intro_paragraph':'Thirty-two topic words and twelve collocations.','theory_sections':theory,'exercise_sets':[{'title':'Make sentences','instructions':'Use the words given.','items':[{'tag':None,'prompt':None,'model_answer':b,'image_id':None} for a,b in write]}]},
 {'skill_label':'Reading','practice_kind':'reading','passage_title':'Feeding People, Protecting the Planet','passage_paragraphs':paras,'question_groups':g}]}
# sentence cards need their key words shown
for it,(a,b) in zip(data['skills'][0]['exercise_sets'][0]['items'],write): it['tag']=a
app=open(H('~/Downloads/GG_Lesson_Architect_v2.html'),encoding='utf8').read()
js=app[app.index('function esc(s){'):app.index('PROMPT CONSTRUCTION')];js=js[:js.rindex('/*')]
tpl=re.search(r'const TEMPLATE_B64 = "([^"]+)"',app)[1]
open(W+'tpl.html','w').write(base64.b64decode(tpl).decode())
out=H('~/Desktop/Food and the Environment - DRAFT.html')
run="ObjC.import('Foundation');const R=p=>ObjC.unwrap($.NSString.stringWithContentsOfFileEncodingError(p,4,null));var TEMPLATE_B64='',imageStore={},imageDims={};function b64ToUtf8(){return R(%s)}const ROMAN=['I','II','III','IV','V','VI'];\n"%json.dumps(W+'tpl.html')
run+=js+"\n$(assembleLesson(%s)).writeToFileAtomicallyEncodingError(%s,true,4,null);'ok'"%(json.dumps(data),json.dumps(out))
open(W+'run.js','w').write(run)
r=subprocess.run(['osascript','-l','JavaScript',W+'run.js'],capture_output=True,text=True);print(r.stdout,r.stderr[:500])
s=open(out).read()
missing=[w for w in info if not re.search(r'(?i)\b'+w,passage)]
print('words not in passage:',missing,'| passage words:',len(passage.split()),'| marked questions:',n[0])
print('personal words:',re.findall(r"\b(?:I|my|we|our|he|she|his|her)\b",re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S))[:10])
