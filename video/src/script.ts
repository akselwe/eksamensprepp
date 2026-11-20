// Fortellerteksten. Én linje = ett lydklipp = ett visuelt steg. Tall skrives med bokstaver.
// 'samleband' er et eksempel fra et datamaskinkurs: bytt det ut med egne videoer.
export type Line = { id: string; text: string };

export const VIDEOS: Record<string, Line[]> = {
  samleband: [
    { id: "s1", text: "Et samlebånd deler hver instruksjon i fem steg: hent, dekod, utfør, minne og skriv tilbake. Mens én instruksjon er i ett steg, er den neste allerede i steget før." },
    { id: "s2", text: "Uten farer tar N instruksjoner fem pluss N minus én sykler. Her har vi fire instruksjoner. La oss se hva som skjer." },
    { id: "s3", text: "add trenger x1. Men lw har først hentet x1 fra minnet etter minnesteget. Det kalles en load-use-fare, og den kan ikke løses med forwarding alene." },
    { id: "s4", text: "Hazard detection-enheten oppdager faren i dekodesteget. Den holder add og instruksjonen bak igjen én sykel, og sender en boble inn i utførsteget." },
    { id: "s5", text: "I neste sykel ligger x1 i MEM/WB-registeret. Forwarding-enheten sender verdien rett inn i ALU-en." },
    { id: "s6", text: "sub trenger x3 fra add, som er én plass foran. Verdien ligger i EX/MEM, og sendes videre derfra." },
    { id: "s7", text: "or trenger også x3, men nå er add to plasser foran. Da kommer verdien fra MEM/WB." },
    { id: "s8", text: "Totalt ni sykler: fem, pluss tre, pluss én stans. Husk til eksamen: load-use koster én stans, selv med forwarding." },
  ],
};
