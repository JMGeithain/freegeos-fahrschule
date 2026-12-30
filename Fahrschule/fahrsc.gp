##############################################################################
#
#  PROJEKT:   Fahrschule 1.0.4 fuer FreeGEOS
#  DATEI:     fahrsc.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     fahrsc.app
longname "Fahrschule"

# Kennung FAHR mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "FAHR"
tokenid    16506

type   appl, process, single
class  FProcessClass
appobj FApp

heapspace 4000
stack     4000

library geos
library ui
library ansic

resource AppResource  ui-object
resource Interface    ui-object
# Die Anzeige laeuft im UI-Thread
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
# je Thema ein Block; geladen wird immer nur das Thema der aktuellen Frage
resource Fragen0      lmem read-only shared
resource Fragen1      lmem read-only shared
resource Fragen2      lmem read-only shared
resource Fragen3      lmem read-only shared
resource Fragen4      lmem read-only shared
resource Fragen5      lmem read-only shared
resource Fragen6      lmem read-only shared
resource Fragen7      lmem read-only shared
resource Fragen8      lmem read-only shared
resource Fragen9      lmem read-only shared
resource QuestCode    code read-only shared
resource SignCode     code read-only shared
resource DrawCode     code read-only shared
resource PageCode     code read-only shared
resource LogicCode    code read-only shared

export FContentClass
export FPanelClass
