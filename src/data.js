export const photos=[
{id:'rouge',title:'Rouge',group:'Noche',place:'Hotel / Luz cálida',caption:'Seda carmesí, reflejos dorados y una entrada inolvidable.',alt:'Elena con vestido largo rojo en un hotel iluminado'},
{id:'studio',title:'Silencio',group:'Estudio',place:'Estudio / Contraste',caption:'Una silueta de negro, precisión y carácter.',alt:'Elena con traje negro en un estudio fotográfico'},
{id:'paris',title:'La ciudad',group:'Exterior',place:'Terraza / Arquitectura',caption:'Entre la piedra, el viento y la luz de la ciudad.',alt:'Elena con abrigo beige en una terraza urbana'},
{id:'lumiere',title:'Lumière',group:'Exterior',place:'Retrato / Luz natural',caption:'La luz encuentra el detalle en un retrato sereno.',alt:'Primer plano de Elena con blusa marfil'},
{id:'verre',title:'Verre',group:'Noche',place:'Galería / Arquitectura',caption:'Borgoña, geometría y reflejos en cristal.',alt:'Elena con vestido largo borgoña en un espacio moderno'},
{id:'bleu',title:'Bleu',group:'Exterior',place:'Exterior / Luz fría',caption:'Un retrato de invierno con el azul como contrapunto.',alt:'Elena con abrigo azul marino al aire libre'}
].map(p=>({...p,src:`./public/images/${p.id}.webp`}));
export const sessions=[{title:'After dark',group:'Noche',photo:'rouge',num:'01',text:'El lenguaje de la noche.'},{title:'In the studio',group:'Estudio',photo:'studio',num:'02',text:'Líneas puras y carácter.'},{title:'Open air',group:'Exterior',photo:'paris',num:'03',text:'Una historia entre ciudades.'}];
export const slides=[{photo:'rouge',ambient:'rouge',label:'ROUGE / HOTEL',description:'El magnetismo de la luz nocturna. Una historia de elegancia, carácter y color.'},{photo:'lumiere',ambient:'lumiere',label:'LUMIÈRE / RETRATO',description:'La belleza de lo esencial. Textura, luz natural y una mirada que cuenta su propia historia.'},{photo:'verre',ambient:'verre',label:'VERRE / ARQUITECTURA',description:'Una silueta entre reflejos. La arquitectura se convierte en parte de la fotografía.'}];
export const groups=['Todas','Noche','Estudio','Exterior','Favoritas'];
export function filteredPhotos(group, favorites){return photos.filter(p=>group==='Todas'||(group==='Favoritas'?favorites.includes(p.id):p.group===group))}
export const wrap=(n,len)=>(n+len)%len;
