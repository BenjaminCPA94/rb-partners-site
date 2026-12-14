(() => {
  const root = document.documentElement;
  const getLang = () => root.lang === 'en' ? 'en' : 'fr';
  const cleanPath = () => {
    const parts = location.pathname.replace(/\/+$/, '').split('/').filter(Boolean);
    if (parts.length >= 2 && parts[parts.length - 2] === 'expertises') return `expertises/${parts.at(-1)}`;
    return parts.at(-1) || 'index.html';
  };

  function ensureMeta(attr, key, value){
    if (!value) return;
    let el = document.head.querySelector(`meta[${attr}="${key}"]`);
    if (!el){
      el = document.createElement('meta');
      el.setAttribute(attr,key);
      document.head.appendChild(el);
    }
    el.setAttribute('content',value);
  }

  function addMeta(){
    const description = document.querySelector('meta[name="description"]')?.content || '';
    // Une instruction robots déjà posée dans le HTML (noindex, par exemple) n'est jamais remplacée.
    if(!document.head.querySelector('meta[name="robots"]')) ensureMeta('name','robots','index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1');
    ensureMeta('property','og:type','website');
    ensureMeta('property','og:site_name','Meyvin');
    ensureMeta('property','og:title',document.title);
    ensureMeta('property','og:description',description);
    ensureMeta('name','twitter:card','summary_large_image');
    ensureMeta('name','twitter:title',document.title);
    ensureMeta('name','twitter:description',description);
  }

  function replaceSchema(id, data){
    document.getElementById(id)?.remove();
    const s = document.createElement('script');
    s.type='application/ld+json';
    s.id=id;
    s.textContent=JSON.stringify(data);
    document.head.appendChild(s);
  }

  function addSchema(){
    const l=getLang();
    const description=document.querySelector('meta[name="description"]')?.content || '';
    const isHome=!!document.querySelector('main#top .hero');
    const serviceName=document.querySelector('h1')?.textContent?.trim() || document.title;
    // L'entité du cabinet est définie une seule fois par page (bloc rb-schema-entity) ; les autres blocs la référencent par son @id.
    let graph=[];
    try{ graph=JSON.parse(document.getElementById('rb-schema-entity')?.textContent||'{}')['@graph']||[]; }catch(e){}
    const orgId=graph.find(n=>n['@type']==='AccountingService')?.['@id'];
    const siteId=graph.find(n=>n['@type']==='WebSite')?.['@id'];
    const provider=orgId?{'@id':orgId}:{
      '@type':'AccountingService',
      name:'Meyvin',
      email:'contact@meyvin-experts.com',
      areaServed:{'@type':'Country',name:'France'},
      availableLanguage:['fr','en']
    };

    if(isHome){
      const canonical=document.querySelector('link[rel="canonical"]')?.href||location.href.split('#')[0];
      replaceSchema('rb-schema-main',{
        '@context':'https://schema.org',
        '@type':'WebPage',
        '@id':canonical+'#webpage',
        url:canonical,
        name:document.title,
        description,
        inLanguage:l,
        ...(siteId?{isPartOf:{'@id':siteId}}:{}),
        ...(orgId?{about:{'@id':orgId}}:{})
      });
    } else if(!location.pathname.includes('/blog/') && (document.body.classList.contains('mission-page') || /expert-comptable|creation-entreprise|facturation-electronique|conseil-dirigeant/.test(location.pathname))){
      replaceSchema('rb-schema-main',{
        '@context':'https://schema.org',
        '@type':'Service',
        name:serviceName,
        description,
        areaServed:{'@type':'Country',name:'France'},
        provider
      });
    }

    const faqItems=[...document.querySelectorAll('details.faq-item')].map(d=>({
      q:d.querySelector('summary')?.textContent?.trim(),
      a:d.querySelector('p')?.textContent?.trim()
    })).filter(x=>x.q&&x.a);
    if(faqItems.length){
      replaceSchema('rb-schema-faq',{
        '@context':'https://schema.org',
        '@type':'FAQPage',
        mainEntity:faqItems.map(x=>({
          '@type':'Question',
          name:x.q,
          acceptedAnswer:{'@type':'Answer',text:x.a}
        }))
      });
    }
  }

  function refresh(){
    addMeta();
    addSchema();
  }

  refresh();
  document.addEventListener('rb:content-upgraded',()=>requestAnimationFrame(refresh));
  new MutationObserver(()=>requestAnimationFrame(()=>{
    document.querySelector('.rb-related')?.remove();
    refresh();
  })).observe(root,{attributes:true,attributeFilter:['lang']});
})();