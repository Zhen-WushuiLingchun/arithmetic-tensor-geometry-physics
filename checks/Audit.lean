import ATGNotes
import Lean

/- Scan every theorem exported by a lecture module, including equation lemmas.
The accompanying Python driver also checks that all source modules were loaded. -/
open Lean

run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[`propext, `Quot.sound, `Classical.choice]
  for mod in env.header.moduleNames, data in env.header.moduleData do
    unless (`ATGNotes).isPrefixOf mod do continue
    IO.println s!"MODULE {mod}"
    for info in data.constants do
      if info.isAxiom then throwError "local axiom {info.name}"
      unless info.isTheorem do continue
      let axs ← collectAxioms info.name
      unless axs.all (allowed.contains ·) do
        throwError "unexpected axiom in {info.name}: {axs}"
      IO.println s!"PASS {info.name} {axs}"
