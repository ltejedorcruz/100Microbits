---- MODULE servicio_a_mesa ----
EXTENDS Naturals, FiniteSets, TLC

(*
   MODELO DEL SERVICIO A MESA CON MARCADORES (Pagers)
   Diccionario: mesa → marcador asignado

   Estados:
     mesas[t] = marcador asignado a mesa t
     mesas[t] = NoMarker (mesa libre)

   Procesos:
       
     - Mostrador asigna marcador libre a mesa libre
     - Camarero libera mesa (entrega pedido)
*)

CONSTANTS
    Markers,        \* conjunto de marcadores
    Tables,         \* conjunto de mesas
    Waiters,         \* Conjunto de camareros
    MAX_CAPACITY    \* Capacidad máxima de marcadores en una mesa

(*********************************************************)
(*                  ALGORITMO PLUSCAL                    *)
(*********************************************************)

(* --algorithm MesaService {

    variables
        tables = [t \in Tables |-> {}];
        markers_in_use = {};

    \* Proceso del mostrador que asigna marcadores a clientes y se sientan en mesas --> Weak Fairness
    fair process (Counter = "Counter")
        variables chosenT = 0, chosenM = 0;
    {
        A:
        while (TRUE) {

            \* Seleccionar marcador libre
            with (m \in (Markers \ markers_in_use)) {
                chosenM := m;
                markers_in_use := markers_in_use \cup {m};
            };

            \* Seleccionar mesa (puede haber varios pedidos en una misma mesa -> max = MAX_CAPACITY)
            with (t \in {tt \in Tables: Cardinality(tables[tt]) < MAX_CAPACITY}) {
                chosenT := t;
            };

            \* Asignar mesa → marcador
            tables[chosenT] := tables[chosenT] \cup {chosenM};
        }
    }

    \* Proceso del camarero que libera mesas --> Strong Fairness (si una mesa puede ser atendida, eventualmente lo será)
    fair+ process (Waiter \in Waiters)
        variables chosenT = 0, chosenM = 0;
    {
        B:
        while (TRUE) {

            \* Elegir mesa con pedidos
            with (t \in {tt \in Tables: tables[tt] /= {}}) {

                chosenT := t;

                \* Elegir un marcador de esa mesa
                with (m \in tables[t]) {

                    chosenM := m;

                    \* Quitarlo del conjunto de marcadores ocupados
                    markers_in_use := markers_in_use \ {m};

                    \* Quitar el marcador de esa mesa 
                    tables[t] := tables[t] \ {m};

                };

            };

        }
    }

    \* Proceso de llevar pedido retardado (llevar pedido olvidado por camarero después de varias vueltas) --> Weak Fairness
    \* PROGRAMARRRRR

} 
*)
\* BEGIN TRANSLATION (chksum(pcal) = "c3c89a97" /\ chksum(tla) = "8205be25")
\* Process variable chosenT of process Counter at line 36 col 19 changed to chosenT_
\* Process variable chosenM of process Counter at line 36 col 32 changed to chosenM_
VARIABLES tables, markers_in_use, chosenT_, chosenM_, chosenT, chosenM

vars == << tables, markers_in_use, chosenT_, chosenM_, chosenT, chosenM >>

ProcSet == {"Counter"} \cup (Waiters)

Init == (* Global variables *)
        /\ tables = [t \in Tables |-> {}]
        /\ markers_in_use = {}
        (* Process Counter *)
        /\ chosenT_ = 0
        /\ chosenM_ = 0
        (* Process Waiter *)
        /\ chosenT = [self \in Waiters |-> 0]
        /\ chosenM = [self \in Waiters |-> 0]

Counter == /\ \E m \in (Markers \ markers_in_use):
                /\ chosenM_' = m
                /\ markers_in_use' = (markers_in_use \cup {m})
           /\ \E t \in {tt \in Tables: Cardinality(tables[tt]) < MAX_CAPACITY}:
                chosenT_' = t
           /\ tables' = [tables EXCEPT ![chosenT_'] = tables[chosenT_'] \cup {chosenM_'}]
           /\ UNCHANGED << chosenT, chosenM >>

Waiter(self) == /\ \E t \in {tt \in Tables: tables[tt] /= {}}:
                     /\ chosenT' = [chosenT EXCEPT ![self] = t]
                     /\ \E m \in tables[t]:
                          /\ chosenM' = [chosenM EXCEPT ![self] = m]
                          /\ markers_in_use' = markers_in_use \ {m}
                          /\ tables' = [tables EXCEPT ![t] = tables[t] \ {m}]
                /\ UNCHANGED << chosenT_, chosenM_ >>

Next == Counter
           \/ (\E self \in Waiters: Waiter(self))

Spec == /\ Init /\ [][Next]_vars
        /\ WF_vars(Counter)
        /\ \A self \in Waiters : SF_vars(Waiter(self))

\* END TRANSLATION 

(*********************************************************)
(*                  PROPIEDADES SAFETY                    *)
(*********************************************************)
(* TypeOK: Verifica que tables sea siempre un mapa 
   de Mesas a un Subconjunto de Marcadores.
*)
TypeOK ==
    /\ tables \in [Tables -> SUBSET Markers]
    /\ markers_in_use \subseteq Markers

(* Consistency: Un marcador no puede estar en 'tables'
   si no está también marcado como 'markers_in_use'.
*)
Consistency ==
    \A t \in Tables : tables[t] \subseteq markers_in_use

(*
   Injective: Un mismo marcador NO puede estar en dos mesas distintas a la vez.
*)
Injective ==
    \A m \in markers_in_use :
        Cardinality({t \in Tables : m \in tables[t]}) <= 1


(*********************************************************)
(* PROPIEDADES LIVENESS                 *)
(*********************************************************)

(* El operador ~> (leads to) se lee: 
   "Si P es verdadero ahora, entonces Q será verdadero en algún momento futuro".
*)

(* MarkerLifecycle:
   Si un marcador 'm' está en uso, garantizamos que en el futuro 
   dejará de estar en uso (el Camarero lo libera).
*)
MarkerLifecycle ==
    \A m \in Markers :
        (m \in markers_in_use) ~> <>(m \notin markers_in_use)

(* TableService:
   Si una mesa 't' tiene un marcador asignado 'm', garantizamos que
   ese marcador específico desaparecerá de esa mesa.
*)
TableService ==
    \A t \in Tables, m \in Markers :
        (m \in tables[t]) ~> (m \notin tables[t])

(* TableEventuallyEmpty:
   Si una mesa tiene pedidos (conjunto no vacío), eventualmente 
   quedará vacía (todos los pedidos entregados).
*)
TableEventuallyEmpty ==
    \A t \in Tables :
        (tables[t] /= {}) ~> (tables[t] = {})

==== 
