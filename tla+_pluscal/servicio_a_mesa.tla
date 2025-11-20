---- MODULE servicio_a_mesa ----
EXTENDS Integers, FiniteSets, TLC

(*
   MODELO DEL SERVICIO A MESA CON MARCADORES (Pagers)
   
   Estructura de datos:
   - Tables: Diccionario donde cada mesa tiene un CONJUNTO de marcadores (puede haber varios pedidos).
   - Markers: Diccionario de estado (array) donde:
       * Valor -1: Marcador libre.
       * Valor >= 0: Marcador en uso (el valor indica el tiempo/vueltas de espera).

   Procesos:
   - Mostrador (Counter): Asigna marcadores libres a mesas con capacidad disponible.
   - Camarero (Waiter): Sirve pedidos priorizando los que han esperado demasiado.
*)

(*********************************************************)
(*                  CONSTANTES DEL MODELO                 *)
(*********************************************************)

CONSTANTS
    Markers,        \* conjunto de marcadores
    Tables,         \* conjunto de mesas
    Waiters,         \* Conjunto de camareros
    MAX_CAPACITY,    \* Capacidad máxima de marcadores en una mesa
    MAX_WAITING      \* Vueltas máximas de un camarero sin servir un pedido

(*********************************************************)
(*                  ALGORITMO PLUSCAL                    *)
(*********************************************************)

(* --algorithm MesaService {

    variables
        tables = [t \in Tables |-> {}];
        markers = [m \in Markers |-> -1];
        markers_in_use = {};

    \* Proceso del mostrador que asigna marcadores a clientes y se sientan en mesas --> Weak Fairness
    fair process (Counter = "Counter")
        variables chosenT = 0, chosenM = 0;
    {
        A:
        while (TRUE) {

            \* Seleccionar marcador libre -> Poner su contador de vueltad a 0 (ocupado)
            with (m \in {mm \in Markers: markers[mm] = -1}) {
                chosenM := m;
                markers[chosenM] := 0;
                markers_in_use := markers_in_use \cup {chosenM};
            };

            \* Seleccionar mesa (puede haber varios pedidos en una misma mesa -> max = MAX_CAPACITY)
            with (t \in {tt \in Tables: Cardinality(tables[tt]) < MAX_CAPACITY}) {
                chosenT := t;
            };

            \* Asignar mesa → marcador (cliente decide mesa donde sentarse)
            tables[chosenT] := tables[chosenT] \cup {chosenM};
        }
    }

    \* Proceso del camarero que libera mesas --> Strong Fairness (si una mesa puede ser atendida, eventualmente lo será)
    fair+ process (Waiter \in Waiters)
        variables chosenT = 0, chosenM = 0;
    {
        B:
        while (TRUE) {

            \* Ver si hay alguna mesa con un pedido sin entregar tras 5 vueltas del camarero --> servir ese pedido
            if (\E m \in Markers: markers[m] >= MAX_WAITING) {
                
                \* Dar servicio a ese marcador:
                with (m \in {mm \in Markers: markers[mm] >= MAX_WAITING}) {

                    chosenM := m;

                };

                \* Encontrar la mesa correspondiente a ese marcador
                with (t \in {tt \in Tables: chosenM \in tables[tt]}) {

                    chosenT := t;

                };

            } else {        \* Elegir pedido aleatorio

                \* Elegir mesa con pedidos
                with (t \in {tt \in Tables: tables[tt] /= {}}) {

                    chosenT := t;
                
                };

                \* Elegir un marcador de esa mesa
                with (m \in tables[chosenT]) {

                    chosenM := m;

                }

            };

            \* Quitar el marcador de esa mesa y de marcasores en uso
            tables[chosenT] := tables[chosenT] \ {chosenM};
            markers_in_use := markers_in_use \ {chosenM};

            \* Resetear contador del marcador liberado a -1 (libre)
            \* Aumentar el contador del resto de marcadores en uso (si su contador es >= 0 --> -1 significa que no es asignado)
            markers := [mm \in Markers |-> 
                IF mm = chosenM THEN 
                    -1
                ELSE IF mm /= chosenM /\ markers[mm] >= 0 THEN 
                    markers[mm] + 1 
                ELSE 
                    markers[mm]
                ];

        }
    }

} 
*)
\* BEGIN TRANSLATION (chksum(pcal) = "4fd5367e" /\ chksum(tla) = "d5d4e0ff")
\* Process variable chosenT of process Counter at line 38 col 19 changed to chosenT_
\* Process variable chosenM of process Counter at line 38 col 32 changed to chosenM_
VARIABLES tables, markers, markers_in_use, chosenT_, chosenM_, chosenT, 
          chosenM

vars == << tables, markers, markers_in_use, chosenT_, chosenM_, chosenT, 
           chosenM >>

ProcSet == {"Counter"} \cup (Waiters)

Init == (* Global variables *)
        /\ tables = [t \in Tables |-> {}]
        /\ markers = [m \in Markers |-> -1]
        /\ markers_in_use = {}
        (* Process Counter *)
        /\ chosenT_ = 0
        /\ chosenM_ = 0
        (* Process Waiter *)
        /\ chosenT = [self \in Waiters |-> 0]
        /\ chosenM = [self \in Waiters |-> 0]

Counter == /\ \E m \in {mm \in Markers: markers[mm] = -1}:
                /\ chosenM_' = m
                /\ markers' = [markers EXCEPT ![chosenM_'] = 0]
                /\ markers_in_use' = (markers_in_use \cup {chosenM_'})
           /\ \E t \in {tt \in Tables: Cardinality(tables[tt]) < MAX_CAPACITY}:
                chosenT_' = t
           /\ tables' = [tables EXCEPT ![chosenT_'] = tables[chosenT_'] \cup {chosenM_'}]
           /\ UNCHANGED << chosenT, chosenM >>

Waiter(self) == /\ IF \E m \in Markers: markers[m] >= MAX_WAITING
                      THEN /\ \E m \in {mm \in Markers: markers[mm] >= MAX_WAITING}:
                                chosenM' = [chosenM EXCEPT ![self] = m]
                           /\ \E t \in {tt \in Tables: chosenM'[self] \in tables[tt]}:
                                chosenT' = [chosenT EXCEPT ![self] = t]
                      ELSE /\ \E t \in {tt \in Tables: tables[tt] /= {}}:
                                chosenT' = [chosenT EXCEPT ![self] = t]
                           /\ \E m \in tables[chosenT'[self]]:
                                chosenM' = [chosenM EXCEPT ![self] = m]
                /\ tables' = [tables EXCEPT ![chosenT'[self]] = tables[chosenT'[self]] \ {chosenM'[self]}]
                /\ markers_in_use' = markers_in_use \ {chosenM'[self]}
                /\ markers' =        [mm \in Markers |->
                              IF mm = chosenM'[self] THEN
                                  -1
                              ELSE IF mm /= chosenM'[self] /\ markers[mm] >= 0 THEN
                                  markers[mm] + 1
                              ELSE
                                  markers[mm]
                              ]
                /\ UNCHANGED << chosenT_, chosenM_ >>

Next == Counter
           \/ (\E self \in Waiters: Waiter(self))

Spec == /\ Init /\ [][Next]_vars
        /\ WF_vars(Counter)
        /\ \A self \in Waiters : SF_vars(Waiter(self))

\* END TRANSLATION 

(*********************************************************)
(*                  SAFETY PROPERTIES                    *)
(*********************************************************)
(* TypeOK: Verifica que tables sea siempre un mapa 
   de Mesas a un Subconjunto de Marcadores.
*)
TypeOK ==
    /\ tables \in [Tables -> SUBSET Markers]
    /\ markers \in [Markers -> Int]

(* Consistency: Un marcador no puede estar en 'tables'
   si no está también marcado como 'markers'.
*)
Consistency ==
    \A t \in Tables : tables[t] \subseteq markers_in_use

(*
   Injective: Un mismo marcador NO puede estar en dos mesas distintas a la vez.
*)
Injective ==
    \A m \in markers_in_use :
        Cardinality({t \in Tables : m \in tables[t]}) <= 1

(* CapacityRespect:
   Verifica que ninguna mesa tenga más marcadores de los permitidos.
   Esto asegura que el proceso 'Counter' respeta el límite MAX_CAPACITY.
*)
CapacityRespect ==
    \A t \in Tables : Cardinality(tables[t]) <= MAX_CAPACITY

(* DataConsistency:
   Verifica la coherencia interna de los datos:
   - Si un marcador está en uso, su contador debe ser >= 0.
   - Si un marcador NO está en uso, su contador debe ser -1.
*)
DataConsistency ==
    /\ \A m \in markers_in_use : markers[m] >= 0
    /\ \A m \in Markers \ markers_in_use : markers[m] = -1


(*********************************************************)
(*                  LIVENESS PROPERTIES                  *)
(*********************************************************)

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

(*********************************************************)
(*                   ACTION PROPERTIES                   *)
(*********************************************************)

(* CheckIncrementStep:
   Verificar que si un camarero no ha llevado el pedido en esta vuelta, 
   se suma +1 al contadore de ese marcador.
   Si el marcador está activo (>=0) Y NO es el que acabamos de servir,
   el siguiente estado debe ser el actual + 1
*)
CheckIncrementStep ==
    [][
        \A w \in Waiters : 
            Waiter(w) => 
                \A m \in Markers : 
                    (markers[m] >= 0 /\ m /= chosenM'[w]) 
                    => 
                    (markers'[m] = markers[m] + 1)
    ]_vars

(* CheckResetStep:
   Una vez el pedido es entregado, se tiene que liberar el marker, 
   y resetear su contador a -1.
*)
CheckResetStep ==
    [][
        \A w \in Waiters :
            Waiter(w) =>
                LET servedMarker == chosenM'[w] IN
                /\ markers'[servedMarker] = -1
                /\ servedMarker \notin markers_in_use'
    ]_vars

(* CheckCreationStep:
   Verificar que simepre que se ejecuta el proceso Counter (se hace un pedido),
   se añade el marcador elegido a los marcadores en uso.
*)
CheckCreationStep ==
    [][
        Counter => (chosenM_' \in markers_in_use')
    ]_vars

==== 
