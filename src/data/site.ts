import reading from './reading.json';

type Link = string | null;

// Everything that changes over time is here. A link that is null is left off the page.
export const now = {
  asOf: 'January 2027',
  building: 'home garage gym',
  reading: reading.title,
  playing: ['Counter-Strike 2', 'Age of Empires II'],
};

export const links = {
  linkedin: 'https://www.linkedin.com/in/somnayak',
  github: 'https://github.com/nayaksom',
  resume: '/som-nayak-resume.pdf' as Link,  // the file is in public/; replace it under the same name to update it
  jimmyPhotos: 'https://jimmy-doodle.com/' as Link,
  jimmyInstagram: 'https://www.instagram.com/jimmy__doodle/',
};

export const jobs = [
  { company: 'Amazon', where: 'Seattle', when: '2020 to now', title: 'Senior Strategic Supply Chain Manager', text: 'I work on supply chain strategy: how things get to where they need to be, with less fuss.' },
  { company: 'Gamma Networks', where: 'Silicon Valley', when: 'Summer 2019', title: 'Product Marketing Manager Intern', text: 'One summer of asking customers questions, planning the product and drawing its screens. The Chrome extension further down comes from that summer.' },
  { company: 'AIV', where: 'Dubai', when: '2014 to 2018', title: 'Business Development Manager', text: 'I helped start the Dubai office and looked after its sales. We sold valves. It is more interesting than it sounds.' },
  { company: 'Pentair', where: 'Dubai', when: '2011 to 2014', title: 'Project Manager', text: 'I ran projects for some very large oil and gas fields. Mostly that meant getting a lot of suppliers to agree on the same week.' },
];

export const schools = [
  { name: 'UNC Kenan-Flagler', text: 'MBA, Marketing and Operations, 2018 to 2020' },
  { name: 'NIT Rourkela', text: 'B.Tech, Metallurgical and Materials Engineering, 2007 to 2011' },
];

export const made = [
  { name: 'A home server', text: 'It runs our apps and the smart home, and teaches me patience.', url: 'https://github.com/nayaksom/home-server' as Link },
  { name: 'Home dashboards', text: 'Screens that show the day at a glance, so nobody has to ask me.', url: 'https://github.com/nayaksom/home-dashboards' as Link },
  { name: 'A Chrome extension', text: 'One click to find sales leads. Made in 2019, still fond of it.', url: 'https://github.com/nayaksom/Grow-Your-Professional-Network' as Link },
];

export const projects = [
  { name: 'Home theatre', url: 'https://github.com/nayaksom/home-theatre' as Link },
  { name: 'Home automation', url: 'https://github.com/nayaksom/home-dashboards' as Link },
  { name: 'Garage gym', url: null as Link },
  { name: 'Yard and garden', url: null as Link },
];
