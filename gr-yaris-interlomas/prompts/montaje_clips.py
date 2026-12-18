import json
STYLE_EXT=("STYLE, CAMERA AND CONTINUITY: photoreal automotive film shot on a real camera, understated documentary realism, realistic exposure, "
 "neutral colour, subtle 35mm grain. One continuous 2-second take that opens exactly on the start frame; no cuts, no transitions, no added blur "
 "effects, only the natural motion blur and focus falloff a real camera records. {cam}")
LOOK_EXT=("LIGHT AND TEXTURE: low warm late-afternoon sun, hard shadows, key-to-fill about 3:1. Matte grey wrap with a soft satin sheen, "
 "forged-carbon roof weave, carbon mirrors, light champagne-bronze 10-spoke wheels, red calipers, soot-darkened stainless exhaust tips.")
ENV_EXT=("ENVIRONMENT: the same track as the start frame, asphalt, kerbs and green hills; the car runs counterclockwise; no timing tower anywhere.")
HOLD_EXT=("HOLD FOR THE FULL TIMELINE: same hatchback, colour, wheels and white GR plate card as the start frame, real proportions; "
 "no added text, logos, people or tower; any driver wears a black helmet in the left seat and there is no passenger.")
STYLE_INT=("STYLE, CAMERA AND CONTINUITY: photoreal automotive film, understated documentary realism, realistic exposure, neutral colour, "
 "subtle 35mm grain. One continuous 2-second take that opens exactly on the start frame; no cuts, no transitions, no added blur effects. {cam}")
HOLD_INT=("HOLD FOR THE FULL TIMELINE: every material, stitching, badge and marking stays exactly as in the start frame; no new lettering; {extra}")
AUDIO_PITS="AUDIO: quiet garage ambience and a distant engine idling; no music, no voice."
clips=[
 dict(n=1,name="Pits · volante",img="0e3fdaf2-c7b0-4812-a37b-d93d3e7f6878",ok="aprobada",use="0,9 s",int=True,
  cam="Fixed 35 mm-equivalent lens, about 63° diagonal field of view. The camera slides very slowly 7 cm to the right, parallel to the dashboard, at an even pace for the whole take, with real parallax between the steering wheel and the dashboard. No zoom, tilt or pan.",
  light="LIGHT AND TEXTURE: warm low sun from the front grazes the top of the dashboard; the cabin sits in soft shade; leather grain and red stitching readable.",
  action="ACTION TIMING: 0–2.0 s — nothing in the cabin moves; a few dust specks drift slowly through the light.",
  audio=AUDIO_PITS, extra="the top edge of the frame stays below the dashboard, so no windscreen and no outside view ever appear."),
 dict(n=2,name="Pits · cabecera GR",img="1ffa203f-facc-46c5-8aa4-50ecc9f8af64",ok="aprobada",use="0,9 s",int=True,
  cam="Fixed 50 mm-equivalent lens, about 47° diagonal field of view. The camera slides very slowly 7 cm to the right at an even pace for the whole take, with real parallax between the headrest and the rear cabin. No zoom, tilt or pan.",
  light="LIGHT AND TEXTURE: low warm sun from the left of the frame lights the front of the headrest, the GR badge and the metal bracket; the rear cabin stays in dim shade.",
  action="ACTION TIMING: 0–2.0 s — nothing moves; the highlight on the metal bracket glides slightly as the camera slides.",
  audio=AUDIO_PITS, extra="the right edge of the frame only ever shows the dark inner B-pillar trim; no door frame, door opening or outdoor view appears."),
 dict(n=3,name="Tacómetro (aguja sube)",img="465758ef-3d58-40fe-a9bf-9c9be387ea97",ok="por confirmar",use="0,8 s",int=True,
  cam="Camera locked to the dashboard on a 50 mm-equivalent lens, about 47° diagonal field of view, with only the fine vibration of a running engine.",
  light="LIGHT AND TEXTURE: dark cabin, the instrument display glowing; soft reflections on the cluster hood.",
  action="ACTION TIMING: 0–0.4 s — idle. 0.4–1.4 s — the engine is revved: the tachometer needle sweeps smoothly up to about 6,000 rpm. 1.4–2.0 s — it falls back to about 4,000 rpm.",
  audio="AUDIO: a sharp three-cylinder rev from inside the cabin; no music, no voice.", extra="only the needle and its glow move."),
 dict(n=4,name="Modo TRACK (perilla)",img="2bb40d33-a116-4ad5-8423-377271770be7",ok="REVISAR: muestra palanca manual",use="0,7 s",int=True,
  cam="Camera locked on a 50 mm-equivalent lens, about 47° diagonal field of view, with a quiet handheld breath.",
  light="LIGHT AND TEXTURE: dark cabin, a soft warm edge light on the hand and the dial.",
  action="ACTION TIMING: 0–0.6 s — the hand in the start frame rests on the round drive-mode dial. 0.6–1.2 s — it turns the dial one click clockwise to the TRACK position and the dial's indicator lights up. 1.2–2.0 s — the hand lets go and stays still.",
  audio="AUDIO: one firm mechanical click of the dial; low engine idle; no music, no voice.", extra="no new lettering; the dial markings stay as they are."),
 dict(n=5,name="POV volante",img="ee18f9ac-2bfb-4e10-9741-ac9917caba4f",ok="por confirmar",use="0,8 s",int=True,
  cam="Onboard camera rigidly mounted inside the cabin behind the driver's head, 24 mm-equivalent lens, about 84° diagonal field of view; the cabin stays locked in frame with only road vibration.",
  light="LIGHT AND TEXTURE: low warm sun outside, the cabin darker; natural motion blur on the track streaming past the windscreen.",
  action="ACTION TIMING: 0–2.0 s — the car runs at about 130 km/h into a left-hand bend; the steering wheel and the gloved hands on it turn smoothly about 15° to the left; the track ahead sweeps to the right.",
  audio="AUDIO: engine at high revs and tyre roar from inside; no music, no voice.", extra="the track runs counterclockwise; no timing tower outside."),
 dict(n=6,name="Capó (estilo Porsche)",img="57524078-7cb0-414f-b38a-70982ba9b446",ok="aprobada",use="0,8 s",int=False,
  cam="Camera rigidly mounted on the car at the front, 28 mm-equivalent lens, about 75° diagonal field of view, keeping the same 20° dutch angle as the start frame; the bonnet and emblem stay locked in frame.",
  action="ACTION TIMING: 0–2.0 s — the car drives straight at about 120 km/h; the asphalt visible at the edge of the frame streams past with natural motion blur; small road vibration through the body.",
  physics="PHYSICS: 1.28-tonne hatchback at constant speed in a straight line; the body moves only a few millimetres on its springs.",
  audio="AUDIO: engine at steady high revs and wind; no music, no voice."),
 dict(n=7,name="Parrilla / intercooler",img="58cf3db3-94a3-4a0b-9e38-261861d4f1d3",ok="aprobada",use="0,7 s",int=False,
  cam="Camera on a tracking vehicle driving ahead of the car at the same speed, 50 mm-equivalent lens, about 47° diagonal field of view, with a gentle handheld float.",
  action="ACTION TIMING: 0–2.0 s — the car holds its place in frame at about 110 km/h; the honeycomb grille and intercooler stay sharp while the road beneath streams toward the camera.",
  physics="PHYSICS: 1.28-tonne car at constant speed; the nose rises and dips a few millimetres over the road surface.",
  audio="AUDIO: intake roar and engine; no music, no voice."),
 dict(n=8,name="Rueda trasera girando",img="62810a63-ef8e-4147-b2b5-03e7494e7c19",ok="por confirmar",use="0,7 s",int=False,
  cam="Camera on a tracking vehicle alongside the car at the same speed, 0.9 m from the wheel, 35 mm-equivalent lens, about 63° diagonal field of view.",
  action="ACTION TIMING: 0–2.0 s — the rear wheel stays fixed in frame while it spins fast at about 120 km/h road speed: the spokes smear into a natural rotational blur, the red caliper stays still and sharp, the asphalt streams past below.",
  physics="PHYSICS: the tyre rolls without slipping; the wheel rotation matches the road speed; the suspension makes small movements over the surface.",
  audio="AUDIO: tyre roar and engine; no music, no voice."),
 dict(n=9,name="Escape en recta",img="d563cfc8-300c-4775-8c7b-04c8a1ff9d3e",ok="por confirmar",use="0,7 s",int=False,
  cam="Camera on a tracking vehicle low behind the rear corner at the same speed, keeping the start-frame angle, 35 mm-equivalent lens, about 63° diagonal field of view.",
  action="ACTION TIMING: 0–2.0 s — the car accelerates down the straight at about 100 km/h; heat shimmer trembles behind the exhaust tip; no flames; the road streams past.",
  physics="PHYSICS: under acceleration the rear squats a few millimetres; the body vibrates slightly.",
  audio="AUDIO: deep exhaust note rising with revs; no music, no voice."),
 dict(n=10,name="Tapabarro (insignia)",img="f2fde568-38da-40ad-81ce-edd784e44b0c",ok="por confirmar",use="0,6 s",int=False,
  cam="Camera on a tracking vehicle alongside at the same speed, 50 mm-equivalent lens, about 47° diagonal field of view.",
  action="ACTION TIMING: 0–2.0 s — the fender badge stays sharp and fixed in frame while the background streams past with natural motion blur at about 110 km/h.",
  physics="PHYSICS: constant speed; the body moves a few millimetres on its springs.",
  audio="AUDIO: engine and wind; no music, no voice."),
 dict(n=11,name="Piano a ras de suelo",img="4bad6aa1-a5ee-4fa0-bec6-ede33523774a",ok="aprobada",use="0,6 s",int=False,
  cam="Camera fixed on the ground next to the kerb, 24 mm-equivalent lens, about 84° diagonal field of view; it does not move.",
  action="ACTION TIMING: 0–2.0 s — the car continues in the direction it already points in the start frame at about 90 km/h; its wheel rides over the kerb, the suspension compresses and rebounds, and the car leaves the frame.",
  physics="PHYSICS: 1.28-tonne car; the tyre deforms slightly on the kerb edge and the body lifts a few centimetres on that side.",
  audio="AUDIO: the drumming of the tyre on the kerb and the engine passing by; no music, no voice."),
 dict(n=12,name="Entrada a la curva",img="1c711dfc-c5dd-4396-805e-2032452ed77f",ok="aprobada",use="0,8 s",int=False,
  cam="Trackside handheld camera, 85 mm-equivalent lens, about 29° diagonal field of view, panning to follow the car with a natural operator's lag and slight shake.",
  action="ACTION TIMING: 0–2.0 s — the car brakes and turns into a left-hand corner at about 110 km/h; the front wheels steer left and the body leans to the outside.",
  physics="PHYSICS: weight transfers forward under braking, the nose dips, then the body rolls about 2° to the outside of the turn.",
  audio="AUDIO: downshift blip, engine and tyre scrub; no music, no voice."),
 dict(n=13,name="Pasada (vidrios oscuros)",img="9150310a-b44c-4bac-a8d6-6b602bb3f121",ok="por confirmar",use="0,6 s",int=False,
  cam="Trackside camera on a tripod head, 50 mm-equivalent lens, about 47° diagonal field of view, panning smoothly with the car.",
  action="ACTION TIMING: 0–2.0 s — the car passes at about 140 km/h; the windows stay dark; the background streams with natural motion blur.",
  physics="PHYSICS: constant speed; wheels rotate to match the road speed.",
  audio="AUDIO: engine passing with a Doppler shift; no music, no voice."),
 dict(n=14,name="Cola lateral",img="af622d4b-71f6-479f-bdfd-fa9bce1442af",ok="por confirmar",use="0,6 s",int=False,
  cam="Camera on a tracking vehicle beside the rear corner at the same speed, 50 mm-equivalent lens, about 47° diagonal field of view.",
  action="ACTION TIMING: 0–2.0 s — the full-width red tail light bar stays sharp in frame while the track streams past at about 110 km/h.",
  physics="PHYSICS: constant speed; small body movements on the springs.",
  audio="AUDIO: exhaust and wind; no music, no voice."),
 dict(n=15,name="Cresta a 150–170 km/h",img="b6ab624d-b057-4682-936f-77ae72511dd0",ok="aprobada",use="0,8 s",int=False,
  cam="Trackside handheld camera, 70 mm-equivalent lens, about 35° diagonal field of view, panning hard to follow the car with natural shake.",
  action="ACTION TIMING: 0–2.0 s — the car crests the rise at about 160 km/h; at the top the suspension unloads and the body rises a few centimetres, then settles as it drops away.",
  physics="PHYSICS: 1.28-tonne car; the springs extend over the crest and compress on landing; wheels keep turning at road speed.",
  audio="AUDIO: engine near the limiter and wind; no music, no voice."),
 dict(n=16,name="Cenital",img="813b82e5-95d3-416b-a2a6-8ecb106525f6",ok="aprobada",use="0,8 s",int=False,
  cam="Drone straight overhead, 24 mm-equivalent lens, about 84° diagonal field of view, flying to follow the car at the same speed so it stays centred.",
  action="ACTION TIMING: 0–2.0 s — the car runs along the track at about 130 km/h in the counterclockwise direction; the asphalt and kerbs stream under it; its hard shadow travels with it.",
  physics="PHYSICS: constant speed; wheels rotate at road speed.",
  audio="AUDIO: distant engine and wind; no music, no voice."),
 dict(n=17,name="Cola (estilo Porsche, cierre)",img="03156f12-3212-4640-b359-22fba1d6d36e",ok="aprobada",use="1,0 s",int=False,
  cam="Camera rigidly mounted on the car at the rear corner, 24 mm-equivalent lens, about 84° diagonal field of view, keeping the start-frame angle; the tail light and body stay locked in frame.",
  action="ACTION TIMING: 0–2.0 s — the car drives straight at about 120 km/h; the asphalt at the edge of the frame streams away with natural motion blur; the tail light bar glows red.",
  physics="PHYSICS: constant speed in a straight line; small road vibration through the body.",
  audio="AUDIO: exhaust note and wind; no music, no voice."),
]
for c in clips:
    if c['int']:
        p=["START FRAME: @Image 1 is the exact first frame.", STYLE_INT.format(cam=c['cam']), c['light'], c['action'], c['audio'], HOLD_INT.format(extra=c['extra'])]
    else:
        p=["START FRAME: @Image 1 is the exact first frame.", STYLE_EXT.format(cam=c['cam']), LOOK_EXT, c['physics'], ENV_EXT, c['action'], c['audio'], HOLD_EXT]
    c['prompt']="\n".join(p)
order=['Pits · volante','Pits · cabecera GR','Modo TRACK (perilla)','Tacómetro (aguja sube)','Capó (estilo Porsche)','Parrilla / intercooler','Rueda trasera girando','Escape en recta','POV volante','Tapabarro (insignia)','Piano a ras de suelo','Entrada a la curva','Pasada (vidrios oscuros)','Cola lateral','Cresta a 150–170 km/h','Cenital','Cola (estilo Porsche, cierre)']
clips.sort(key=lambda c: order.index(c['name']))
for i,c in enumerate(clips): c['n']=i+1
json.dump(clips,open('montaje_clips.json','w'),ensure_ascii=False,indent=1)
