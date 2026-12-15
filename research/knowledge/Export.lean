import Lean
import ForcedTetrahedralFrame
import HalfSpaceTwoBoundedRegions
import TetradScheme
import HadamardCubeFrame
import GramMatrixTetradEquation
import WalshEigenmodes
import RecursiveTriforceClosure
import FlywheelTetradGeometry
import TetradFlywheelConvergence
import RecursiveFieldClosureResponse
import ConstitutiveLaw
import TugOfWar
import AqualEnergy
import BimondInteraction
import NetFieldRule
import KhrononPreferredFrame
import MountainScale
import ClosureSurface
import TetrahedralAngle

open Lean in
run_cmd do
  let env ← getEnv
  let mods := env.header.moduleNames
  let ours := env.header.imports.map (·.module)
  for m in ours do
    if m == `Init || m == `Lean then continue
    let some idx := env.getModuleIdx? m | continue
    for info in env.header.moduleData[idx.toNat]!.constants do
      let mut deps := #[]
      for n in info.getUsedConstantsAsSet do
        if let some j := env.getModuleIdxFor? n then
          if ours.contains mods[j.toNat]! && mods[j.toNat]! != `Init && mods[j.toNat]! != `Lean then
            deps := deps.push n.toString
      let kind := if info.isTheorem then "theorem" else "term"
      let range ← findDeclarationRangesCore? info.name
      let line := range.map (·.selectionRange.pos.line)
      let ax ← if info.isTheorem then collectAxioms info.name else pure #[]
      let signature ← if line.isSome then Elab.Command.liftTermElabM do
          return (← Meta.ppExpr info.type).pretty
        else pure ""
      IO.println (Json.compress (Json.mkObj [
        ("module", toJson m.toString), ("name", toJson info.name.toString),
        ("kind", toJson kind), ("dependencies", toJson deps),
        ("line", toJson line), ("signature", toJson signature),
        ("axioms", toJson (ax.map Name.toString))]))
