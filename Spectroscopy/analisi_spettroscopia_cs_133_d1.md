# Analisi Dati — Spettroscopia Doppler e Sub-Doppler della Riga D1 del $^{133}\text{Cs}$

Questo documento raccoglie in modo sistematico l'intera pipeline di analisi dei dati sperimentali acquisiti all'oscilloscopio per la transizione D1 ($6^2S_{1/2} \to 6^2P_{1/2}$, $\lambda \approx 894.59\text{ nm}$) del Cesio-133, con particolare attenzione ai punti critici di calibrazione, scelta del modello di fit (Gaussiana vs Voigt) ed estrazione di temperatura $T$ e densità atomica $n$.

---

## 1. Struttura dei dati e fisica della scansione laser

I file CSV acquisiti all'oscilloscopio contengono l'asse temporale (`seconds`, convertito in millisecondi per stabilità numerica nei fit) e il segnale DC del fotodiodo (`dc`, in Volt), proporzionale all'intensità trasmessa $I(t)$ attraverso la cella di Cesio di lunghezza $L = 7.5 \pm 0.08\text{ cm}$ ($0.075 \pm 0.0008\text{ m}$).

### Perché analizziamo la rampa di discesa e in che ordine compaiono le righe
La modulazione triangolare della corrente del laser a diodo DBR produce due semi-periodi: una rampa di salita e una di discesa. Noi selezioniamo la **rampa di discesa** (circa $250\text{–}295\text{ ms}$), dove la tensione DC diminuisce nel tempo.

È fondamentale verificare l'ordinamento in frequenza delle 4 transizioni iperfini su questa rampa:
1. **Comportamento del laser DBR:** al diminuire della corrente di iniezione diminuiscono sia la potenza ottica emessa (quindi la tensione DC scende) sia il riscaldamento della cavità, il che fa **diminuire la lunghezza d'onda $\lambda$**. Poiché $\nu = c/\lambda$, lungo la rampa di discesa la **frequenza $\nu$ aumenta** da sinistra verso destra.
2. **Schema dei livelli del $^{133}\text{Cs}$ D1 (Steck):** rispetto al baricentro della transizione ($\nu_0 = 335.116048807\text{ THz}$):
   * Stato fondamentale $6^2S_{1/2}$: $F=4$ sta a $+4.021776\text{ GHz}$, $F=3$ sta a $-5.170855\text{ GHz}$ (splitting fondamentale: $9.192631770\text{ GHz}$).
   * Stato eccitato $6^2P_{1/2}$: $F'=4$ sta a $+0.510860\text{ GHz}$, $F'=3$ sta a $-0.656820\text{ GHz}$ (splitting eccitato: $1.167680\text{ GHz}$).
3. **Impronta digitale delle ampiezze:** procedendo a frequenza crescente, le 4 transizioni compaiono nell'ordine **profonda – media – [gap] – debole – profonda**, in perfetto accordo con i dati sperimentali sulla rampa di discesa (mentre sulla rampa di salita compaiono specchiate).

| Ordine (sx $\to$ dx) | Transizione | Detuning $\Delta\nu$ da $\nu_0$ (GHz) | Coefficiente $c_{F,i}$ | Peso relativo $w_i$ |
| :--- | :---: | :---: | :---: | :---: |
| 1ª | $F=4 \to F'=3$ | $-4.678596$ | $7/12$ | $21/64$ |
| 2ª | $F=4 \to F'=4$ | $-3.510916$ | $5/12$ | $15/64$ |
| 3ª | $F=3 \to F'=3$ | $+4.514035$ | $7/36$ | $7/64$ |
| 4ª | $F=3 \to F'=4$ | $+5.681715$ | $7/12$ | $21/64$ |

---

## 2. Pre-processing: baseline e legge di Beer-Lambert

Poiché la potenza emessa dal laser varia lungo la rampa di corrente, il segnale di fondo in assenza di assorbimento $I_0(t)$ non è costante. Per rimuovere questo andamento e applicare la legge di Beer-Lambert:

1. **Selezione delle regioni fuori risonanza (`baseline_mask`):** si isolano i tratti della rampa lontani dalle 4 buche di assorbimento (prima della 1ª buca, nel grande piatto centrale tra la 2ª e la 3ª buca, e dopo la 4ª buca).
2. **Fit polinomiale con `np.polyfit` e valutazione con `np.polyval`:**
   * `np.polyfit(t_out, v_out, deg=2)` trova i coefficienti $[a, b, c]$ della parabola $I_0(t) = a t^2 + b t + c$ che minimizza gli scarti quadratici sui soli punti fuori risonanza.
   * `np.polyval(coeff, t_all)` valuta quel polinomio su **tutti** i punti della rampa, interpolando in modo continuo l'intensità incidente $I_0(t)$ anche *dentro* le buche di assorbimento.
3. **Normalizzazione e logaritmo:** si calcola la trasmittanza $T(t) = \frac{I(t)}{I_0(t)}$ e si passa al logaritmo naturale:
   $$\ln\bigl(T(t)\bigr) = -K(t) L$$
   dove $K$ è il coefficiente di assorbimento e $L$ la lunghezza della cella. Questo passaggio linearizza il segnale rispetto alla densità atomica $n$ e rende la profondità della buca direttamente proporzionale a $K L$.

---

## 3. Spettroscopia Sub-Doppler: estrazione dei centri di risonanza $t_0$

Sullo spettro sub-Doppler (`lnT_sub`), il fascio di pump contro-propagante scava uno stretto picco di trasparenza (**Lamb dip**) al centro di ciascuna buca Doppler, in corrispondenza degli atomi con velocità longitudinale nulla ($v_z = 0$).

Per determinare con precisione i 4 istanti temporali $t_0$ delle risonanze, si isola ciascuna delle 4 buche e si esegue un fit locale con la somma di una Gaussiana negativa (inviluppo Doppler) e una Lorentziana positiva (Lamb dip):
$$f(t) = c_0 - A_g \exp\!\left(-\frac{(t - t_g)^2}{2\sigma^2}\right) + \frac{A_l}{1 + \left(\frac{t - t_0}{\gamma}\right)^2}$$

I 4 centri $t_0$ estratti dal fit sub-Doppler (ad esempio, per il dataset a $23^\circ\text{C}$: $253.748$, $258.191$, $285.326$, $289.192\text{ ms}$) costituiscono i punti di ancoraggio per convertire l'asse dei tempi in frequenza.

---

## 4. Calibrazione tempo $\to$ frequenza: evoluzione del metodo e punti critici

Osservando i 4 tempi $t_0$ a $23^\circ\text{C}$, emerge immediatamente un fatto sperimentale cruciale:
* La distanza temporale tra i primi due picchi ($F=4 \to F'=3$ e $F=4 \to F'=4$) è $\Delta t_1 = 4.443\text{ ms}$.
* La distanza temporale tra gli ultimi due picchi ($F=3 \to F'=3$ e $F=3 \to F'=4$) è $\Delta t_2 = 3.866\text{ ms}$.

Entrambe le coppie corrispondono esattamente allo **stesso** splitting in frequenza ($1.167680\text{ GHz}$), ma impiegano tempi diversi del $15\%$! Ciò dimostra che **la scansione in frequenza del laser non è lineare**: la velocità di scansione $d\nu/dt$ accelera lungo la rampa, passando da **$262.80\text{ MHz/ms}$** nella coppia $F=4$ a **$302.03\text{ MHz/ms}$** nella coppia $F=3$.

### Perché i metodi globali falliscono sulla larghezza Doppler
In assenza delle frange dell'interferometro di Michelson (che nei nostri CSV non erano registrate su `channel2`), abbiamo testato diversi approcci prima di arrivare alla soluzione ottimale:

1. **Polinomio globale di grado 2 (`np.polyfit(t0_peaks, freq_known, deg=2)`):** con 4 punti e 3 parametri liberi, la parabola non passa esattamente per i 4 picchi e lascia residui di $\pm 18\text{–}28\text{ MHz}$. Di conseguenza, la spaziatura interna di ciascun doppietto viene sovrastimata di $\sim 43\text{–}50\text{ MHz}$ ($\approx +4\%$). Questo errore del $+4\%$ sulla scala in frequenza si trasmette direttamente a $\sigma$ e, poiché $T_K \propto \sigma^2$, gonfia la temperatura di $\approx +25\text{ K}$.
2. **Pendenza media unica (`mean_slopes`):** usare un'unica pendenza media ($\sim 289\text{ MHz/ms}$) stira il primo doppietto e comprime il secondo, producendo residui di oltre $130\text{ MHz}$ e temperature fortemente incoerenti tra le 4 righe. *(Nota tecnica: moltiplicare `t_dopp * mean_slopes` senza sottrarre l'offset sposta l'intero asse a $+75\text{ GHz}$, facendo fallire silenziosamente `curve_fit` che restituisce il `p0` iniziale.)*
3. **Interpolazione lineare a tratti (`np.interp`):** fissa i residui a zero sui 4 picchi, ma introduce un cambio brusco di pendenza (da $262.8$ a $295.8\text{ MHz/ms}$) esattamente sul centro della 2ª e della 3ª buca, deformandone asimmetricamente un fianco.

### La soluzione corretta: calibrazione lineare separata per coppia
Si divide lo spettro Doppler in **due finestre indipendenti**, una per la coppia $F=4$ (righe 1–2) e una per la coppia $F=3$ (righe 3–4), calibrando ciascuna coppia con la propria pendenza locale:

$$\text{scale}_{\text{pair}} = \frac{\Delta\nu_{F'=3 \leftrightarrow F'=4}}{t_0(F'=4) - t_0(F'=3)} = \frac{1.167680\text{ GHz}}{t_0(\text{idx2}) - t_0(\text{idx1})}$$

$$\nu_{\text{pair}}(t) = \nu_{\text{known}}(\text{idx1}) + \bigl(t - t_0(\text{idx1})\bigr) \cdot \text{scale}_{\text{pair}}$$

#### Punti critici chiariti:
* **Perché usiamo solo lo splitting $1.167680\text{ GHz}$ ($F'=3 \leftrightarrow F'=4$) e mai quello da $9.192632\text{ GHz}$ ($F=3 \leftrightarrow F=4$)?**
  Dentro ciascuna coppia le due transizioni partono dallo stesso stato fondamentale ($F=4$ per la prima coppia, $F=3$ per la seconda) e arrivano ai due livelli eccitati $F'=3$ e $F'=4$: la loro distanza è quindi *sempre* $1.167680\text{ GHz}$. Lo splitting fondamentale da $9.19\text{ GHz}$ attraversa invece tutto il vuoto centrale di $\sim 27\text{ ms}$, lungo il quale la velocità di scansione del laser varia sensibilmente. Usarlo darebbe una velocità media non rappresentativa né della prima né della seconda coppia. Usare lo splitting eccitato dentro ciascuna coppia misura invece la pendenza esatta esattamente dove risiedono le buche.
* **Significato della formula $\nu_{\text{pair}}(t)$:**
  È una semplice legge lineare di cinematica ("posizione = posizione iniziale + velocità $\times$ tempo trascorso"). Si fissa il 1° picco della coppia come origine di riferimento: $(t - t_0(\text{idx1}))$ è il tempo trascorso rispetto al 1° picco, moltiplicandolo per $\text{scale}_{\text{pair}}$ (in GHz/ms) si ottiene lo spostamento in frequenza, e sommando $\nu_{\text{known}}(\text{idx1})$ si ottiene il detuning assoluto. Per costruzione, per $t = t_0(\text{idx1})$ restituisce esattamente $\nu_{\text{known}}(\text{idx1})$ e per $t = t_0(\text{idx2})$ restituisce esattamente $\nu_{\text{known}}(\text{idx2})$, senza spigoli interni alla finestra.

---

## 5. Fit dello spettro Doppler: dalla Gaussiana pura al profilo di Voigt

### Perché la temperatura Doppler è così sensibile a $\sigma$
La larghezza Doppler (deviazione standard in frequenza $\sigma_\nu$) è legata alla temperatura $T$ (in Kelvin) dalla relazione:
$$\sigma_\nu = \nu_0 \sqrt{\frac{k_B T}{M c^2}} \quad \Longrightarrow \quad T_K = \frac{\sigma_\omega^2 \, M c^2}{k_B \, \omega_0^2}$$

Per il $^{133}\text{Cs}$ D1 a $23^\circ\text{C}$ ($296.15\text{ K}$), il valore teorico è **$\sigma_\nu = 152.2\text{ MHz}$** ($\text{FWHM} = 358.3\text{ MHz}$). Poiché $T_K \propto \sigma^2$, la propagazione dell'incertezza mostra che **ogni errore relativo su $\sigma$ raddoppia su $T_K$**:
$$\frac{u(T)}{T_K} = 2\,\frac{u(\sigma)}{\sigma}$$

Di conseguenza:
* un errore del $+4\%$ su $\sigma$ aumenta $T_K$ del $+8\%$ ($\approx +25\text{ K}$);
* un errore del $+12\%$ su $\sigma$ ($\sigma \approx 171\text{ MHz}$) aumenta $T_K$ del $+25\%$ ($\approx +75\text{ K}$, trasformando $23^\circ\text{C}$ in $\sim 100^\circ\text{C}$).

### Il profilo di Voigt: convoluzione e separazione di $\sigma$ e $\gamma$
Anche dopo aver corretto la calibrazione per coppia, un fit con una **Gaussiana pura** continua a sovrastimare $\sigma$ (dando $\sim 162\text{ MHz} \to 62^\circ\text{C}$ sulla coppia $F=3$). Il motivo è fisico:

1. **Convoluzione Gaussiana $\otimes$ Lorentziana:** ogni singolo atomo assorbe secondo una **Lorentziana** di mezza larghezza $\gamma$ (HWHM), determinata dalla larghezza naturale ($\Gamma/2\pi = 4.56\text{ MHz}$) più tutti gli allargamenti omogenei/strumentali (power broadening del fascio di probe, larghezza di riga del laser DBR, eventuale pompaggio ottico). Nei nostri dati sub-Doppler i Lamb dip mostrano infatti una $\gamma \approx 28\text{–}33\text{ MHz}$ ($\text{FWHM} \approx 60\text{ MHz}$).
2. La distribuzione di Maxwell-Boltzmann delle velocità atomiche "spalma" questa Lorentziana secondo una **Gaussiana** di larghezza $\sigma$. Il profilo osservato è la loro **convoluzione**, cioè il **profilo di Voigt** $V(\nu - \mu;\, \sigma, \gamma)$.
3. **Perché prima l'allargamento extra finiva in $\sigma$ e ora va in $\gamma$:** la Gaussiana decade molto rapidamente lontano dal centro, mentre la Lorentziana ha **code molto più lunghe e pesanti** ($\propto 1/\Delta\nu^2$). Un fit puramente Gaussiano non possiede il parametro $\gamma$: per riuscire a seguire anche le code lorentziane dei dati reali, è costretto a gonfiare l'unico parametro di larghezza disponibile ($\sigma$). Il fit Voigt dispone invece di due parametri con effetti geometrici distinti: $\gamma$ cattura l'andamento delle code (allargamento non termico), permettendo a $\sigma$ di isolare il solo contributo termico Doppler.

### Il modello `double_voigt` nel codice
Per ciascuna coppia di transizioni si fitta simultaneamente la somma di due profili di Voigt con $\sigma$ e $\gamma$ **condivisi** (gli atomi sono nella stessa cella alla stessa temperatura e illuminati dallo stesso laser):
$$\ln\bigl(T(\nu)\bigr) = c_0 - \text{Area}_1 \, V(\nu - \mu_1;\, \sigma, \gamma) - \text{Area}_2 \, V(\nu - \mu_2;\, \sigma, \gamma)$$

#### Punti critici chiariti:
* **Perché `voigt_profile` è moltiplicato per `area1` e `area2`?**
  In `scipy.special`, `voigt_profile(x, sigma, gamma)` è normalizzato ad **area unitaria** ($\int_{-\infty}^{+\infty} V(x;\,\sigma,\gamma)\,dx = 1$), a differenza di $\exp(-x^2/2\sigma^2)$ che ha *altezza massima* unitaria. Senza un fattore moltiplicativo davanti, tutte le buche sarebbero vincolate ad avere area $1\text{ GHz}$. Moltiplicando per `area1` e `area2`, questi due parametri del fit rappresentano **direttamente le aree integrate** $\int K(\nu)L\,d\nu$ (in GHz) delle due buche.
* **Perché si scrive `nu - mu1` e `nu - mu2`?**
  Esattamente come nella Gaussiana `nu - mu`, `voigt_profile(x, ...)` è centrato in $x = 0$; passare `nu - mu1` e `nu - mu2` centra ciascuna delle due curve sulla rispettiva frequenza di risonanza.
* **Origine del valore `0.152` nella stima iniziale `area1_0`:**
  Nel codice scriviamo `area1_0 = -np.min(y_pair[m1]) * 0.152 * np.sqrt(2 * np.pi)` esclusivamente come **valore iniziale (`p0`)** per `curve_fit`. Il numero `0.152` (in GHz) non è preso a occhio: è la larghezza Doppler teorica del $^{133}\text{Cs}$ D1 a $23^\circ\text{C}$ ($\sigma_\nu = 152.2\text{ MHz}$). Moltiplicando la profondità del picco per $\sigma\sqrt{2\pi}$ si ottiene subito un ordine di grandezza accurato dell'area della buca da cui far partire l'ottimizzatore.

### Effetto di bordo all'inizio della rampa (Causa 2)
Anche con calibrazione per coppia e fit Voigt, la coppia $F=4$ ($253.7\text{–}258.2\text{ ms}$) restituisce una $\sigma$ leggermente più alta ($160.0\text{ MHz} \to 54.2^\circ\text{C}$) rispetto alla coppia $F=3$ ($151.1\text{ MHz} \to 18.8^\circ\text{C}$). Ciò accade perché la prima riga ($F=4 \to F'=3$) si trova a soli $\sim 3.7\text{ ms}$ dal punto di inversione della rampa ($250\text{ ms}$), dove la scansione del laser non si è ancora stabilizzata e stira il profilo. La **coppia $F=3$**, situata nella zona centrale e regolare della rampa, è quindi il riferimento fisicamente più affidabile per la stima di $T$.

---

## 6. Estrazione della densità atomica $n$ ed equivalenza tra formula Gaussiana e Voigt

A partire dal coefficiente di dipolo della transizione $i$-esima:
$$s_i = \frac{c_{F,i} \cdot 9\pi \, \Gamma \, \varepsilon_0 \, \hbar \, c^3}{\omega_{\text{res}}^3}$$
con $\Gamma = 2\pi \times 4.5612\text{ MHz}$ e $\omega_{\text{res}} = 2\pi (\mu_i + 335116.049)\times 10^9\text{ rad/s}$, la densità atomica $n_i$ è proporzionale all'area integrata dello spettro di assorbimento $\int K(\omega)\,d\omega$.

### Dimostrazione dell'equivalenza algebrica tra vecchio e nuovo script
Nel **vecchio script (fit Gaussiano)**, il prefattore davanti a $\frac{\varepsilon_0 \hbar c \cdot 16}{\omega_{\text{res}} s_i}$ era:
$$\text{prefattore}_{\text{Gauss}} = k \cdot \sigma_{\text{rad}} \cdot \sqrt{\frac{2}{\pi}}$$
dove $k = A / L$ (con $A$ altezza della Gaussiana) e $\sigma_{\text{rad}} = 2\pi \cdot 10^9 \cdot \sigma_{\text{GHz}}$.

Riscrivendo $\sqrt{\frac{2}{\pi}} = \frac{\sqrt{2\pi}}{\pi}$ e sostituendo $k$ e $\sigma_{\text{rad}}$, otteniamo:
$$k \cdot \sigma_{\text{rad}} \cdot \sqrt{\frac{2}{\pi}} = \frac{A}{L} \cdot \bigl(2\pi \cdot 10^9 \cdot \sigma_{\text{GHz}}\bigr) \cdot \frac{\sqrt{2\pi}}{\pi} = \frac{2\pi \cdot 10^9 \cdot \overbrace{\bigl(A \cdot \sigma_{\text{GHz}} \cdot \sqrt{2\pi}\bigr)}^{\text{Area}_{\text{GHz}}}}{L} \cdot \frac{1}{\pi}$$

Il termine tra parentesi è esattamente l'**area integrata della buca in GHz** ($\text{Area}_{\text{GHz}}$). Nel **nuovo script (fit Voigt)**, questo valore esce già direttamente dal parametro `area_val` del fit; definendo `area_rad = 2 * np.pi * 1e9 * area_val`, il prefattore diventa semplicemente:
$$\text{prefattore}_{\text{Voigt}} = \frac{\text{area\_rad}}{L} \cdot \frac{1}{\pi}$$

Le due espressioni sono matematicamente identiche e rappresentano entrambe $\frac{1}{\pi}\int K(\omega)\,d\omega$. Di conseguenza, la densità media ottenuta con i due metodi coincide entro meno dello $0.5\%$ ($5.55 \times 10^9\text{ cm}^{-3}$ vs $5.57 \times 10^9\text{ cm}^{-3}$ a $23^\circ\text{C}$).

---

## 7. Riepilogo dei risultati e spunti per la relazione

### A) Confronto dei metodi sul dataset a temperatura fissa ($23^\circ\text{C}$, `CSV24_NEW`)

| Metodo di analisi | Coppia / Righe | $\sigma_D$ (MHz) | $\gamma_L$ (MHz) | $T$ stimata ($^\circ\text{C}$) | Densità media $\bar{n}$ ($\text{cm}^{-3}$) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `polyfit` (deg=2) + 4 Gaussiane | Tutte e 4 | $158.5\text{–}174.4$ | — | $48\text{–}116$ | $5.55 \times 10^9$ |
| `np.interp` a tratti + 4 Gaussiane | Tutte e 4 | $160.2\text{–}167.4$ | — | $55\text{–}85$ | $5.55 \times 10^9$ |
| **Calibrazione per coppia + Doppio Voigt** | $F=4$ (righe 1–2) | $159.97 \pm 0.33$ | $12.93 \pm 0.65$ | $54.2 \pm 1.3$ *(bordo rampa)* | — |
| **Calibrazione per coppia + Doppio Voigt** | **$F=3$ (righe 3–4)** | **$151.07 \pm 0.28$** | **$21.24 \pm 0.52$** | **$18.8 \pm 1.1$** | **$(5.57 \pm 0.76) \times 10^9$** |

*(Valore teorico atteso a $23^\circ\text{C}$: $\sigma_D = 152.2\text{ MHz}$.)*

### B) Andamento della densità atomica con la temperatura della cella
Applicando la pipeline ai dataset a temperatura crescente si osserva chiaramente l'aumento esponenziale della densità del vapore di Cesio (legge di Clausius-Clapeyron / tensione di vapore):

| Dataset | Temperatura nominale | Profondità ottica max $A$ ($F=4\to 3$) | Densità media $\bar{n}$ ($\text{cm}^{-3}$) |
| :--- | :---: | :---: | :---: |
| `CSV24_NEW` | $23^\circ\text{C}$ | $0.31$ | $5.57 \times 10^9$ |
| `CSV39` | $39^\circ\text{C}$ | $1.28$ | $2.10 \times 10^{10}$ |
| `CSV44` | $44^\circ\text{C}$ | $1.88$ | $3.01 \times 10^{10}$ |

### C) Checklist dei punti chiave da discutere nella relazione
1. **Confrontare prima $\sigma_D$ e poi $T$:** riportare sempre il confronto tra la larghezza misurata ($151.1\text{–}160.0\text{ MHz}$) e quella teorica ($152.2\text{ MHz}$), evidenziando che l'accordo in $\sigma$ è ottimo ($0\text{–}5\%$) e spiegando matematicamente perché in $T$ l'errore raddoppia ($u(T)/T_K = 2\,u(\sigma)/\sigma$).
2. **Giustificare la calibrazione per coppia:** mostrare i due valori diversi di pendenza locale ($262.8$ vs $302.0\text{ MHz/ms}$) come prova diretta della non linearità della rampa in corrente del laser DBR in assenza di linearizzazione con interferometro di Michelson.
3. **Giustificare il profilo di Voigt:** collegare la presenza della componente Lorentziana $\gamma \approx 13\text{–}21\text{ MHz}$ ai Lamb dip allargati osservati in sub-Doppler (power broadening, larghezza di riga del laser, pompaggio ottico).
4. **Discutere gli errori sistematici sulla densità $n$:** notare che l'errore statistico dal fit + lunghezza cella ($\sim 1\%$) è molto minore della dispersione tra le 4 transizioni ($\sim 14\%$) e dello scarto rispetto alla tensione di vapore ideale (dovuto principalmente a pompaggio ottico iperfine da parte del probe e temperatura effettiva del punto freddo della cella).