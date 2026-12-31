"""Builds the case pages (case/<slug>/index.html), the case list (cases/index.html), sitemap.xml and robots.txt.

Run from the site folder:  python _build/cases.py
To add a case: add one entry to CASES (newest first), put its thumbnail in img/v/<video id>.webp, run this again.
Rules: only facts from the official record; someone not convicted is "charged" or "accused"; never name children.
"""
import html, json, os, re

SITE = "https://evidenceroomfiles.com"
YT = "https://www.youtube.com/@TheEvidenceRoomFiles-YTTV"
UPDATED = "2026-12-30"

CASES = [
 {
  "slug": "ocala-ajike-owens-shooting-susan-lorincz-2023",
  "vid": "cg-yb2Ufy4o", "len": "24:02",
  "title": "The Ajike Owens Shooting in Ocala, Florida: The Real Bodycam Behind Netflix's The Perfect Neighbor",
  "short": "The Real Bodycam Behind Netflix's The Perfect Neighbor",
  "meta": "Ocala, Florida, June 2, 2023: Susan Lorincz shot her neighbor Ajike Owens through a locked door. The bodycam, the 911 calls, the interview and the verdict, from the official record.",
  "facts": [("Date", "June 2, 2023"), ("Place", "Ocala, Marion County, Florida"), ("Agency", "Marion County Sheriff's Office"),
            ("Outcome", "Guilty of manslaughter with a firearm; sentenced to 25 years")],
  "story": [
   "On Friday night, June 2, 2023, Susan Lorincz, 58, called 911 about children she said were trespassing near her apartment on Southwest 108th Lane in Ocala, Florida. About two and a half minutes after that call ended, she called again. She had fired one shot through her own locked front door. On the other side stood her neighbor, Ajike \"AJ\" Owens, a mother of four. Ajike Owens died.",
   "The record goes back more than a year before that night. Marion County deputies had been called to the same neighbors again and again between February 2022 and April 2023, and their body cameras recorded those visits.",
   "Four days after the shooting, on June 6, 2023, detectives questioned Lorincz in an interview room. Our video goes through her account claim by claim and sets each claim next to the record: her phone's call log, the neighbors' cameras and statements, the detective's own test of the door, and the trial testimony about the door and the shot.",
  ],
  "status": "Susan Lorincz was arrested at the end of that interview. On August 16, 2024, a jury found her guilty of manslaughter with a firearm. On November 25, 2024, she was sentenced to 25 years in prison. Ajike Owens' children are not named or shown in our video.",
  "chapters": """0:00 Ocala, Florida - June 2, 2023
1:17 The calls before: February 2022 to April 2023
3:33 The door: her two 911 calls and the body camera
6:20 Four days: stand your ground
7:04 Her story vs the 911 log
12:14 Through the door: no peephole, the aim, the door test
16:17 Fear or anger: the skates, the tablet, the law
20:20 The charge: the arrest in the interview room
21:28 The verdict and the sentence""",
  "sources": ["Marion County Sheriff's Office: body-camera video of June 2, 2023, interview-room video of June 6, 2023, body-camera video of earlier calls (February 2022 to April 2023) and 911 audio",
              "Marion County Circuit Court: trial, verdict and sentencing (August and November 2024)",
              "Office of the State Attorney, Fifth Judicial Circuit: the charging decision, as reported",
              "News reports by WKMG News 6, WESH 2 News, FOX 35 Orlando, WCJB TV20 and ABC News"],
  "links": [],
 },
 {
  "slug": "racine-clayton-park-police-shooting-2023",
  "vid": "QYjb0BBDtbo", "len": "27:26",
  "title": "Racine, Wisconsin: The Clayton Park Police Shooting, Bodycam and Drone Video (May 2023)",
  "short": "The Moment Police Realized the Broken Arm Was a Trap",
  "meta": "Racine, Wisconsin, May 21-22, 2023: an armed man hid in the brush at Clayton Park after a traffic stop. Bodycam, squad and drone video, the 911 call and the district attorney's decision.",
  "facts": [("Date", "May 21-22, 2023"), ("Place", "Clayton Park, Racine, Wisconsin"), ("Agency", "Racine Police Department; investigated by the Wisconsin DOJ"),
            ("Outcome", "The district attorney ruled the use of force lawful; no charges")],
  "story": [
   "Just before midnight on May 21, 2023, a Racine police officer stopped a green Range Rover. The car was wanted after shots were fired at a woman in nearby Mount Pleasant about two hours earlier: after an argument at home, the driver had fired several shots toward his wife as she ran.",
   "At the stop on Howland Avenue, the driver ran into Clayton Park and hid in the tall grass. A police drone found his heat signature. For about sixteen minutes officers called to him over a squad car's loudspeaker. He told them he had a broken leg, a broken arm and no gun.",
   "Then a five-officer team with a ballistic shield moved in. After the shots, it was an hour and twenty minutes before anyone reached him. Our video sets the night against what the district attorney, the medical examiner and his own phone records later showed.",
  ],
  "status": "Timothy Burgess, 38, of Racine, died at the scene. No officer was hurt. A Glock pistol was found in his right hand. In July 2023 the Racine County District Attorney ruled that the officers' use of force was lawful, and no charges were filed.",
  "chapters": """0:00 Clayton Park, 12:29 AM, and the stop on Howland Avenue
1:49 The green Range Rover
3:41 Clayton Park
5:14 The brush
12:21 The shield
15:07 Ten feet
19:35 The wait
26:10 The letter""",
  "sources": ["Wisconsin Department of Justice, Division of Criminal Investigation, case file 23-4039: body-worn cameras, squad cameras, the police drone, radio, the 911 call, gas station cameras and neighbors' phone videos",
              "Racine County District Attorney Patricia J. Hanson, decision letter of July 21, 2023",
              "Wisconsin DOJ release of May 22, 2023",
              "News reports by TMJ4, FOX6, CBS 58 and WPR"],
  "links": [("The district attorney's decision letter (Racine County)", "https://racinecounty.com/home/showpublisheddocument/45497/638255400155770000")],
 },
 {
  "slug": "chicago-north-lawndale-foot-chase-shooting-2025",
  "vid": "oSNZfauHLWs", "len": "19:35",
  "title": "Chicago, North Lawndale: The Foot Chase That Ended in a Police Shooting, Bodycam (February 2025)",
  "short": "North Lawndale Foot Chase Turns Into a Shootout",
  "meta": "Chicago, February 2, 2025: a ladder call in North Lawndale became a six-minute foot chase and a police shooting. Bodycam, dashcam, 911 calls and radio released by COPA.",
  "facts": [("Date", "February 2, 2025"), ("Place", "North Lawndale, Chicago, Illinois"), ("Agency", "Chicago Police Department, 10th District; videos released by COPA"),
            ("Outcome", "The man died; COPA investigates whether policy was followed")],
  "story": [
   "On Sunday morning, February 2, 2025, a building owner in North Lawndale saw a man in a ski mask climbing a ladder at the back of his house, and called 911.",
   "Officers from the Tenth District found the man at the front of the building. He ran. For the next six minutes they chased him through back yards, gangways and alleys between Central Park Avenue, Millard and Lawndale, while the radio said he had a gun.",
   "Our video follows the whole morning from the released record: the officers' body cameras, police dashcams, a home security camera, a neighbor's phone video, two 911 calls and the police radio.",
  ],
  "status": "Kurt Kilbert, 28, died at Mount Sinai Hospital. The police reports list five officers who fired, 23 rounds in all. No officer was hit. About five weeks later, Chicago's Civilian Office of Police Accountability (COPA) released the videos. COPA investigates whether the shooting followed department policy. Kurt Kilbert was never charged with a crime.",
  "chapters": """0:00 He's got a firearm
0:41 The ladder
1:16 Get on the floor
2:54 The foot chase
5:26 Shots fired at the police (bodycam)
7:46 Still got the gun
11:15 Walking slowly
15:00 Twenty-three rounds
17:40 The files""",
  "sources": ["City of Chicago, Civilian Office of Police Accountability (COPA), video release, Log 2025-0000547: body-worn cameras, in-car cameras, a home security camera, a phone video, 911 calls, OEMC radio and the officers' reports"],
  "links": [("COPA case page, Log 2025-0000547", "https://www.chicagocopa.org/case/2025-0000547/")],
 },
 {
  "slug": "sacramento-44th-street-officers-ambushed-2022",
  "vid": "hHL7T3_4uoM", "len": "20:29",
  "title": "Sacramento, 44th Street: Four Officers Shot At, the Helicopter Hunt and the Verdict (April 2022)",
  "short": "He Shot at Four Sacramento Officers. The Bodycam Shows What Happened Next",
  "meta": "Sacramento, April 14, 2022: four officers in one patrol car were shot at on 44th Street. Bodycam, helicopter and drone video, 911 calls, and the October 2026 jury verdict.",
  "facts": [("Date", "April 14, 2022"), ("Place", "44th Street and 23rd Avenue, Sacramento, California"), ("Agency", "Sacramento Police Department"),
            ("Outcome", "Jose Borrego convicted of four attempted murders of peace officers (Oct. 2026)")],
  "story": [
   "At 6:42 in the evening on Thursday, April 14, 2022, four Sacramento police officers in one patrol car tried to stop a silver Nissan. It drove away. About a minute later the driver was waiting for them out of his car on 44th Street, with a gun.",
   "The police helicopter followed the Nissan across the county from 7:09 PM. At 7:16 PM the driver looked straight up at it; on the radio the crew said: \"He looked at us and stopped.\" He got back in the car. Drones later searched over the empty Nissan, and the evening ended at the Natoma light rail station, with a police dog.",
   "Our video puts the whole evening back on one clock: the patrol car and body cameras, a camera on a house, the helicopter, the drones, the police radio, and three 911 calls: two made before the shooting, and one from the driver's father during the arrest. The helicopter video has no sound, so the radio was placed on it by street names and landmarks.",
  ],
  "status": "One of the four officers had a minor injury to the face. On October 19, 2026, a Sacramento County jury convicted Jose Borrego of four counts of premeditated attempted murder of a peace officer, and of attempted murder for another shooting earlier the same day on 65th Street. Prosecutors said he fired sixteen times at the officers. Sentencing was set for November 6, 2026; we have not found a public report of the sentence.",
  "chapters": """0:00 The stop - Sacramento, April 14, 2022
1:43 Two calls
3:11 From above
4:43 He looks at the helicopter
6:07 Cosumnes River Boulevard
7:33 Under the trees
9:12 Lost on Highway 50
10:04 The empty car
11:32 Natoma station
15:26 The police dog
17:23 His father calls 911
18:24 Is this the same man?
19:11 Half past two""",
  "sources": ["Sacramento Police Department, case 22-105434: in-car, body-worn, helicopter, drone and third-party video, police radio and 911 recordings",
              "Sacramento County District Attorney's Office: verdict and charges, as announced",
              "News reports by The Sacramento Bee, Police1 and CBS Sacramento"],
  "links": [("Sacramento Police: the April 14, 2022 incident page", "https://www.cityofsacramento.gov/police/police-transparency/incidents-of-public-interest/officer-involved-shootings/april-14--2022")],
 },
 {
  "slug": "fargo-officers-ambushed-crash-scene-2023",
  "vid": "DhSWqCwW8Tg", "len": "19:25",
  "title": "Fargo, North Dakota: Three Officers Shot at a Crash Scene, the Bodycam (July 14, 2023)",
  "short": "He Shot Three Officers at a Crash Scene. The Bodycam Shows What Happened Next",
  "meta": "Fargo, North Dakota, July 14, 2023: officers working a minor crash on 25th Street South were ambushed. Bodycam and in-car video released by Fargo Police and the North Dakota Attorney General.",
  "facts": [("Date", "July 14, 2023"), ("Place", "25th Street South, Fargo, North Dakota"), ("Agency", "Fargo Police Department; reviewed by the North Dakota Attorney General"),
            ("Outcome", "Officer Jake Wallin was killed; the Attorney General ruled Officer Zach Robinson's use of deadly force justified")],
  "story": [
   "On the afternoon of July 14, 2023, four Fargo police officers were working a minor two-car crash on 25th Street South. In a small parking lot beside the scene, a man investigators say had circled the crash for fifteen minutes was waiting in a parked car.",
   "The officers were Zach Robinson, the trainee he was riding with, Jake Wallin, 23, and Andrew Dotas and Tyler Hawes. Our video shows what each camera recorded that afternoon, in the order it happened, using the body cameras and in-car camera released by the Fargo Police Department and the North Dakota Attorney General.",
   "It then turns to what investigators found in the car and to the Attorney General's briefings of July 19 and August 17, 2023. Everything about the gunman's plans is told as investigators describe it.",
  ],
  "status": "Officer Jake Wallin, 23, was killed. Two other officers and a bystander were wounded. Officer Zach Robinson shot the gunman, who died. On July 19, 2023, North Dakota Attorney General Drew Wrigley ruled that Officer Robinson's use of deadly force was justified.",
  "chapters": """0:00 Shots fired at a crash scene
1:32 The fender bender on 25th Street South
5:02 The silver car in the lot - three cameras, one moment
8:57 75 feet - Officer Robinson's body camera
13:54 What investigators found in the car
16:16 Officer Jake Wallin, the wounded officers and the official finding""",
  "sources": ["Fargo Police Department video release of the July 14, 2023 incident: body cameras and in-car camera",
              "North Dakota Attorney General Drew Wrigley: briefings of July 19 and August 17, 2023, with Bureau of Criminal Investigation evidence photos",
              "Fargo Police Department interview with Officer Zach Robinson (October 2023)",
              "News reports by KARE 11, WCCO, FOX 9, ABC News, WDAY / InForum, KFGO, Valley News Live, the Associated Press, the Star Tribune and MPR News"],
  "links": [],
 },
 {
  "slug": "san-jose-sergeant-shot-corvette-chase-2026",
  "vid": "rrTjNzPebOE", "len": "19:42",
  "title": "San Jose: A Stolen Corvette, Three Gun Battles and a Sergeant Shot, the Bodycam (January 2026)",
  "short": "He Shot a Police Sergeant in the Head. The Bodycam Shows What Happened Next",
  "meta": "San Jose, January 21, 2026: a carjacked Corvette, a 45-mile chase to Hollister and back, three gun battles and a sergeant shot. Bodycam, helicopter, 911 and radio released by San Jose Police.",
  "facts": [("Date", "January 21, 2026"), ("Place", "San Jose and Hollister, California"), ("Agency", "San Jose Police Department, with Hollister Police and the San Benito County Sheriff's Office"),
            ("Outcome", "The driver died; Sgt. Gerardo Silva survived; reviews by two district attorneys pending")],
  "story": [
   "On January 21, 2026, a man stole a green Corvette at gunpoint in San Jose, California. Less than two hours later, after a 45-mile chase to Hollister and back and three gun battles with police, it ended at the corner of Julian and Notre Dame in downtown San Jose, in broad daylight.",
   "Our video tells it through the people who were there: the 911 call, the police radio, the San Jose police helicopter, Air 3, nine officers' body cameras, the witnesses in Hollister and San Jose, and the police chief.",
  ],
  "status": "Mohamed Husien, 30, of Davis, California, died at the scene. San Jose Police Sgt. Gerardo Silva was shot in the hand and the head and left the hospital the next day. As of November 2026, the Santa Clara County District Attorney's review of the San Jose shooting and the Monterey County District Attorney's review of the Hollister shootings had not been made public. An alleged accomplice, Edward Macias, was charged with robbery and carjacking and has not been convicted. Husien's family says he was in a mental-health crisis.",
  "chapters": """0:00 "Shots fired, shots fired"
1:19 The Corvette
3:41 Air Three
6:27 North
8:07 Julian and Notre Dame
12:50 The dogs
16:25 The tapes""",
  "sources": ["San Jose Police Department: critical incident briefing (body-worn cameras, Air 3 helicopter, 911 call and radio) and press conference, Chief Paul Joseph",
              "Hollister Police Department and San Benito County Sheriff's Office: public statements",
              "News reports by KTVU FOX 2, KPIX CBS News Bay Area, ABC7 News Bay Area, KRON4, NBC Bay Area, KCRA 3, KSBW, KQED, the San Francisco Chronicle, the Mercury News and Police1"],
  "links": [],
 },
 {
  "slug": "cyrus-minnesota-deputy-josh-owen-shooting-2023",
  "vid": "NfhEJP1BoIE", "len": "20:04",
  "title": "Cyrus, Minnesota: Deputy Josh Owen Shot in a Kitchen, the Bodycam (April 15, 2023)",
  "short": "He Shot a Deputy in His Kitchen. The Bodycam Shows What Happened Next",
  "meta": "Cyrus, Minnesota, April 15, 2023: Pope County Deputy Josh Owen was killed at a domestic call on his 44th birthday. Body and squad cameras, radio and interviews from the Minnesota BCA case file.",
  "facts": [("Date", "April 15, 2023"), ("Place", "Stromen Street, Cyrus, Pope County, Minnesota"), ("Agency", "Pope County Sheriff's Office and Starbuck Police; investigated by the Minnesota BCA"),
            ("Outcome", "Deputy Josh Owen was killed; the gunman died; the Pope County Attorney found the use of force justified")],
  "story": [
   "On Saturday evening, April 15, 2023, his 44th birthday, Pope County Sheriff's Deputy Josh Owen, Deputy Brody Merrill and Starbuck police officer Alex Olson answered a third-party domestic call at an apartment on Stromen Street in Cyrus, Minnesota.",
   "Our video follows the call from the beginning, from the Minnesota Bureau of Criminal Apprehension's closed case file: the dispatch radio, the squad cameras on the drive, Deputy Owen's microphone inside the kitchen as he talks with the man at the table, the three body cameras at 7:33 PM, the radio after the shots, and the BCA's recorded interviews with Deputy Merrill and with the neighbor who called 911.",
   "The man, Bryan Nygard, 34, drew a .45 pistol when he was told to stand up. The shooting lasted about eight seconds; the state crime lab matched 26 shots. Deputy Merrill's vest stopped one round, and the backup gun on Officer Olson's ankle stopped another.",
  ],
  "status": "Deputy Josh Owen was pronounced dead at Glacial Ridge Hospital in Glenwood that night. Bryan Nygard died at the scene. In July 2023 the Pope County Attorney found the deputies' use of force justified. In memory of Deputy Joshua Owen, Pope County Sheriff's Office, end of watch April 15, 2023.",
  "chapters": """0:00 "Can you stand up for me?" - Cyrus, Minnesota
0:56 Part 1 - The call: the neighbor who dialed 911
1:44 The dispatch radio and the drive
4:38 Part 2 - Code four
5:58 Deputy Merrill: what she told him
7:51 Part 3 - The microphone: inside the kitchen
9:56 7:32 PM, his body camera
10:52 After the shots: the radio
13:22 Part 4 - Eight seconds
15:26 Part 5 - CPR
17:03 Part 6 - The apartment
17:33 Part 7 - What went right, and where the risk was
18:42 Part 8 - Glenwood""",
  "sources": ["Minnesota Bureau of Criminal Apprehension, case 2023-368, closed case file obtained by records request: body-worn and squad-camera video of Deputy Josh Owen, Deputy Brody Merrill and Officer Alex Olson, merged radio traffic, interview audio and the investigative report",
              "Pope County Sheriff's Office and BCA news conference of April 16, 2023",
              "Pope County Attorney Neil Nelson's decision of July 2023, as reported by WCCO and Alpha News",
              "News reports by KARE 11, WCCO, FOX 9, KSTP, the Alexandria Echo Press, Patch and Police1"],
  "links": [],
 },
 {
  "slug": "lexington-kentucky-trooper-shot-airport-traffic-stop-2025",
  "vid": "3R1IOQ4ZPb0", "len": "17:40",
  "title": "Lexington, Kentucky: A Trooper Shot at an Airport Traffic Stop, the Bodycam and Dashcam (July 13, 2025)",
  "short": "He Shot a Trooper at an Airport Traffic Stop. The Bodycam Shows What Happened Next",
  "meta": "Lexington, Kentucky, July 13, 2025: Trooper Jude Remilien was shot from the back seat of a pickup on Terminal Drive at Blue Grass Airport. His dashcam and body camera, released by Kentucky State Police.",
  "facts": [("Date", "July 13, 2025"), ("Place", "Terminal Drive, Blue Grass Airport, Lexington, Kentucky"), ("Agency", "Kentucky State Police; Lexington Police Department"),
            ("Outcome", "The trooper survived and returned to duty; the gunman was shot and killed by Lexington officers")],
  "story": [
   "At 11:35 on Sunday morning, July 13, 2025, Kentucky State Police Trooper Jude Remilien stopped a black pickup on Terminal Drive, the road into Blue Grass Airport, after a license plate reader alert. Forty seconds after he asked the back seat for identification, shots came from inside the truck and hit him in the leg.",
   "Our video uses his own dashcam and body camera, released by the Kentucky State Police: the stop, the shots from both cameras, the pickup's driver who refused to run, and the family on their way to a flight who kept the trooper alive with two belts until an airport police officer arrived with a real tourniquet.",
   "The gunman, Guy House, 47, drove away. Lexington police say he carjacked a woman at a retirement community and went to Richmond Road Baptist Church, where he killed Beverly Gumm, 72, and her daughter Christina Combs, 34, and wounded two other people, before three Lexington officers shot and killed him.",
  ],
  "status": "Trooper Jude Remilien survived and went back to full duty on January 28, 2026. Guy House was killed by Lexington police the same day. The Kentucky State Police investigated. In memory of Beverly Gumm and Christina Combs.",
  "chapters": """0:00 Shots from the back seat - Lexington, Kentucky
1:02 Part 1 - The plate reader: Terminal Drive, 11:34 AM
2:19 Part 2 - The back window: the shots
3:26 Part 3 - Shot in the leg: both cameras
5:39 Part 4 - The belt: strangers in the grass
9:30 Part 5 - I'm not going to run: the driver, and the airport officer
12:56 Part 6 - Sixteen miles: Richmond Road Baptist Church
14:20 Part 7 - The man in the back seat
15:18 Part 8 - What went right, and where the risk was
16:18 Part 9 - The trooper""",
  "sources": ["Kentucky State Police: Trooper Jude Remilien's dashcam and body-camera release, October 23, 2025",
              "Lexington Police Department: news conferences of July 13 and 14, 2025; officer names released July 19, 2025",
              "News reports by WKYT, WLKY, WHAS11, FOX 56, LEX 18, WTVQ and Police1"],
  "links": [],
 },
 {
  "slug": "fort-smith-arkansas-officer-shot-dwi-stop-2026",
  "vid": "4ybg6mBLfRw", "len": "18:59",
  "title": "Fort Smith, Arkansas: An Officer Shot in the Neck at a DWI Stop, the Bodycam (May 17, 2026)",
  "short": "He Shot a Rookie Officer in the Neck. The Bodycam Shows What Happened Next",
  "meta": "Fort Smith, Arkansas, May 17, 2026: Officer Kyle Newman was shot in the neck at a DWI stop at McClure Amphitheater. His body camera, police radio and the prosecutor's ruling.",
  "facts": [("Date", "May 17, 2026"), ("Place", "McClure Amphitheater and Interstate 540, Fort Smith, Arkansas"), ("Agency", "Fort Smith Police Department; investigated by the Arkansas State Police"),
            ("Outcome", "The officer survived and returned to work; the driver died; the prosecutor ruled the officers who fired were justified")],
  "story": [
   "Just after 1 a.m. on Sunday, May 17, 2026, Fort Smith Officer Kyle Newman walked up to a white pickup stuck in a ditch at McClure Amphitheater, a city park that had closed at 10. Eleven minutes into a DWI investigation, the driver climbed back into his truck, and a single gunshot hit Officer Newman in the neck. He fired back as he fell.",
   "Our video is built on his own body camera, released by the Fort Smith Police Department, minute by minute: the stop, the eye test, the call for a second officer, the seven seconds at the driver's door, and what happened next on Interstate 540, from police radio, a witness's helmet camera and the prosecutor's letter.",
  ],
  "status": "Joshua Keller, 27, of Fort Smith, died at the end of the pursuit. Prosecuting Attorney Daniel Shue ruled that the four officers who fired were justified under Arkansas law; the Arkansas State Police investigated. Officer Newman spent weeks in intensive care, went home on June 10, 2026, received the department's Medal of Valor and a Purple Heart, and returned to work.",
  "chapters": """0:00 Shot in the neck - Fort Smith, Arkansas
0:45 Part 1 - The ditch: McClure Amphitheater, 1:08 AM
3:00 Part 2 - The park closes at ten: the eye test
5:59 Part 3 - Meet me on three: the call for a second officer
8:24 Part 4 - Detained
9:30 Part 5 - Seven seconds: the shot, replayed
10:44 Part 6 - Officer down
12:41 Part 7 - Ninety-five miles an hour: the chase on I-540
16:05 Part 8 - What went right, and where the risk was
17:13 Part 9 - The officer""",
  "sources": ["Fort Smith Police Department: Officer Kyle Newman's body-camera release (September 14, 2026), news conference of May 17, 2026",
              "Fort Smith police radio",
              "Prosecuting Attorney Daniel Shue's letter of September 3, 2026, as reported by the Arkansas Democrat-Gazette",
              "Arkansas State Police statement",
              "News reports by 5NEWS (KFSM) and 40/29 News (KHBS)"],
  "links": [],
 },
 {
  "slug": "coggon-iowa-deputy-shot-caseys-2021",
  "vid": "l-j8n9p48wM", "len": "18:47",
  "title": "Coggon, Iowa: A Deputy Shot Seven Times at a Casey's, the Store Cameras and Dash Cam (June 20, 2021)",
  "short": "He Shot a Deputy 7 Times. The Store Cameras Show What Happened Next",
  "meta": "Coggon, Iowa, June 20, 2021: Linn County Deputy Will Halverson was shot seven times answering a robbery alarm at a Casey's. Store and dash cameras, the manhunt, the trial and the sentence.",
  "facts": [("Date", "June 20, 2021"), ("Place", "Casey's General Store, Coggon, Linn County, Iowa"), ("Agency", "Linn County Sheriff's Office"),
            ("Outcome", "Convicted of attempted murder of a peace officer; sentenced to up to 92 years")],
  "story": [
   "On June 20, 2021, Linn County Deputy Will Halverson answered a robbery alarm at a Casey's gas station in Coggon, Iowa. The robber was waiting inside the door. The deputy was shot seven times, and the gunman took his gun.",
   "A deputy's dash cam followed the van to a closed bridge. A 14-hour manhunt followed; it ended when a KCRG news crew spotted a man walking along the highway.",
   "Our video tells it in the order it happened: the store's kitchen camera and the 911 call, the dash cam chase, the deputy's own words, and the trial, as shown in the State's exhibits and courtroom video.",
  ],
  "status": "Stanley Donahue, of Chicago, was convicted on February 21, 2023 of attempted murder of a peace officer and nine other counts, and was sentenced on May 5, 2023 to up to 92 years in prison. Deputy Will Halverson survived.",
  "chapters": """0:00 Deputy shot at a Casey's in Coggon, Iowa - the store cameras
1:58 The robbery, the walk-in cooler and the 911 call
5:27 The deputy walks in - "please don't kill me"
8:04 Dash cam: the chase to the closed bridge
11:20 The 14-hour manhunt and the TV news crew
13:58 The trial, the verdict and the sentence""",
  "sources": ["Trial testimony and State's exhibits as published by The Gazette (Cedar Rapids), February 2023",
              "KCRG-TV9 trial and verdict coverage",
              "Linn County Sheriff's Office statements, as reported by KWWL, Local 5 WOI and the Associated Press",
              "Iowa's News Now interviews with Deputy Will Halverson"],
  "links": [],
 },
 {
  "slug": "joplin-missouri-officers-shot-2022",
  "vid": "GPFnOIitrhc", "len": "19:54",
  "title": "Joplin, Missouri: Two Officers Killed After a Call About Jeans, the Bodycam (March 8, 2022)",
  "short": "He Shot Two Joplin Officers. The Bodycam Shows What Happened Next",
  "meta": "Joplin, Missouri, March 8, 2022: a call about a $180 pair of jeans ended with Cpl. Ben Cooper and Officer Jake Reed killed and Officer Rick Hirshey wounded. Bodycam, in-car camera, 911 and radio.",
  "facts": [("Date", "March 8, 2022"), ("Place", "Joplin, Missouri"), ("Agency", "Joplin Police Department; investigated by the Missouri State Highway Patrol"),
            ("Outcome", "Cpl. Ben Cooper and Officer Jake Reed were killed; Officer Rick Hirshey was wounded; the gunman was killed by officers")],
  "story": [
   "On March 8, 2022, two Joplin, Missouri police officers answered a call about a $180 pair of jeans. Officer Jake Reed's body camera recorded the man he asked to sit down on a curb, and what followed: a struggle, a stolen patrol car, a chase with shots fired at officers, and a white minivan where a third officer drove straight toward the gunfire.",
   "Our video uses the body camera, in-car camera, 911 and radio audio released by the Joplin Police Department and narrated by Chief Sloan Rowland. The moment the two officers were shot is not shown in the release; the chief describes it. Everything about the man on the curb is told as police describe it.",
  ],
  "status": "Cpl. Ben Cooper, 46, and Officer Jake Reed, 27, were killed. Officer Rick Hirshey, 53, was wounded and later returned to duty. The gunman was shot and killed by officers at the end of the chase.",
  "chapters": """0:00 Asked to sit down - the Joplin police bodycam
1:39 The 911 call from The Buckle
6:30 The curb - Officer Reed's bodycam
8:34 The stolen patrol car chase on Range Line Road
11:37 The white minivan - Officer Hirshey's dashcam
14:43 Cpl. Ben Cooper, Officer Jake Reed and Officer Rick Hirshey""",
  "sources": ["Joplin Police Department video release narrated by Chief Sloan Rowland (July 22, 2022, released under the Missouri Sunshine Law): body camera, in-car camera, 911 and radio audio",
              "City of Joplin news conferences of March 9 and March 10, 2022",
              "Missouri State Highway Patrol and Jasper County Prosecuting Attorney findings, as reported by KZRG and the Joplin Globe",
              "News reports by KOAM, KSNF/KODE, KY3, KSDK, FOX4 Kansas City and 5NEWS"],
  "links": [],
 },
 {
  "slug": "cameron-wisconsin-officers-killed-traffic-stop-2023",
  "vid": "PqhCyJZ_L8U", "len": "20:16",
  "title": "Cameron, Wisconsin: Officers Hunter Scheel and Emily Breidenbach Killed at a Traffic Stop, the Bodycam (April 8, 2023)",
  "short": "Bodycam Shows a Rifle Attack on 2 Wisconsin Officers in 45 Seconds",
  "meta": "Cameron, Wisconsin, April 8, 2023: Chetek Officer Emily Breidenbach and Cameron Officer Hunter Scheel were killed at a traffic stop on County Highway SS. Bodycam, security camera, 911, radio and drone from the Wisconsin DOJ file.",
  "facts": [("Date", "April 8, 2023"), ("Place", "County Highway SS, just outside Cameron, Barron County, Wisconsin"), ("Agency", "Cameron and Chetek Police; investigated by the Wisconsin DOJ Division of Criminal Investigation"),
            ("Outcome", "Officer Emily Breidenbach, 32, and Officer Hunter Scheel, 23, were killed; the driver, Glenn Perry, 50, died at the hospital; the District Attorney found both officers acted lawfully")],
  "story": [
   "On the afternoon of April 8, 2023, Chetek Officer Emily Breidenbach and Cameron Officer Hunter Scheel stopped a man on County Highway SS, just outside Cameron, Wisconsin. The day before, every officer in Barron County had been warned about him. They waited for each other and treated it as a high-risk stop. When he opened his door, he had an AR-15 rifle. In about 45 seconds, both officers were down.",
   "Our video uses the record released by the Wisconsin Department of Justice: Officer Scheel's body camera, a security camera across the road, the radio and the alert about the driver, the whole 911 call from a driver who stopped, the dispatchers' phone lines, the deputies who came next, the medical helicopter calls and the investigators' drone. Officer Breidenbach's body camera and both dash cameras were not part of the release; what happened at her car comes from the District Attorney's report.",
  ],
  "status": "Officer Emily Breidenbach, 32, and Officer Hunter Scheel, 23, were killed. Glenn Perry, 50, died at the hospital from a bullet to the leg. In May 2023 the Barron County District Attorney found that both officers acted lawfully, in self-defense and in defense of others.",
  "chapters": """0:00 County Highway S S, Cameron - April 8, 2023
2:02 Part 1 - Highway S S
2:41 Part 2 - Forty Five Seconds
3:51 Part 3 - The Shoulder
9:08 Part 4 - The Rifle On The Ground
14:11 Part 5 - The Warning
17:48 Part 6 - The Report""",
  "sources": ["Wisconsin Department of Justice, Division of Criminal Investigation - released case file 23-2826: body-worn cameras, a squad camera, a security camera, the drone, 3D scans of the squad cars, radio and the 911 call",
              "Barron County District Attorney Brian H. Wright, report of May 19, 2023",
              "Wisconsin DOJ release of April 10, 2023",
              "Reports by the Associated Press, WPR, FOX 9 and the Leader-Telegram"],
  "links": [],
 },
 {
  "slug": "chicago-dexter-reed-seat-belt-stop-96-shots-2024",
  "vid": "o8Yiav60RCw", "len": "19:35",
  "title": "Chicago: Dexter Reed Seat Belt Stop, 96 Shots in 41 Seconds, the Bodycam (March 21, 2024)",
  "short": "Seat Belt Traffic Stop Turns Into 96 Shots in 41 Seconds",
  "meta": "Chicago, March 21, 2024: a seat belt stop at Ferdinand and Avers. Dexter Reed raised his window, an officer was shot, and four officers fired about 96 times in 41 seconds. Bodycam, home camera, 911 and radio from COPA.",
  "facts": [("Date", "March 21, 2024"), ("Place", "Ferdinand Street and Avers Avenue, West Side, Chicago, Illinois"), ("Agency", "Chicago Police Department; investigated by the Civilian Office of Police Accountability (COPA)"),
            ("Outcome", "Officer Gregory Saint Louis was shot in the arm and survived; Dexter Reed, 26, died; the State's Attorney said no officer would be charged")],
  "story": [
   "Just after six in the evening on March 21, 2024, five Chicago police tactical officers in plain clothes and vests stopped a white GMC at Ferdinand Street and Avers Avenue on the West Side. The reason given was a seat belt. The driver, Dexter Reed, 26, lowered a window and then raised it again. For eighteen seconds officers shouted at him to unlock the doors. Then came the first shot.",
   "Our video uses the record released by COPA: the officers' body cameras put back on one clock, a camera on a house at the corner, a neighbor's phone, the 911 calls, the police radio, a patrol car that heard the shots from another street and the city's gunshot sensors. COPA said in April 2024 that the evidence it had seen appeared to confirm that Mr. Reed fired first, and that four officers returned fire approximately 96 times in 41 seconds. No wound or medical care is shown.",
  ],
  "status": "Officer Gregory Saint Louis was shot in the arm and survived. Dexter Reed was pronounced dead at Mount Sinai Hospital. On August 13, 2025, Cook County State's Attorney Eileen O'Neill Burke said no officer would be charged. In April 2024 COPA's chief had raised serious concerns about the validity of the traffic stop, and in February 2026 the Chicago Sun-Times reported that COPA had sustained one of fifteen allegations, for excessive force.",
  "chapters": """0:00 "Roll the windows down" - Chicago, March 21, 2024
1:55 Part 1 - The Stop
2:36 The same seconds from a home camera
3:14 The 911 calls
4:03 A patrol car on another street hears it
5:27 Part 2 - Where Is the Gun?
7:25 Beside the white GMC
9:37 The four who fired
12:19 The police radio
14:10 Part 3 - Forty-One Seconds
15:13 The city's gunshot sensors
17:15 Part 4 - Two Files
18:21 Part 5 - No Charges""",
  "sources": ["Civilian Office of Police Accountability (COPA), log 2024-0003052: body-worn camera, in-car and third-party video, OEMC police radio and 911 calls, ShotSpotter recordings, Chicago Police Department case, crash and tactical response reports, press statement of April 9, 2024",
              "Statements and later events as reported by WTTW News, the Chicago Sun-Times, ABC7 Chicago, WBEZ, CBS News Chicago and NBC 5 Chicago"],
  "links": [],
 },
 {
  "slug": "chicago-officer-ella-french-traffic-stop-2021",
  "vid": "uui_6ieNf9g", "len": "16:49",
  "title": "Chicago: Officer Ella French Killed, Officer Carlos Yanez Jr. Wounded at a Traffic Stop, the Bodycam (August 7, 2021)",
  "short": "He Shot Two Chicago Officers at a Traffic Stop. The Bodycam Shows What Happened Next",
  "meta": "Chicago, August 7, 2021: an expired plate stop at 63rd and Bell in West Englewood. Officer Ella French was killed and Officer Carlos Yanez Jr. wounded. Body cameras, neighbors' cameras, ShotSpotter and radio from COPA.",
  "facts": [("Date", "August 7, 2021"), ("Place", "63rd Street and Bell Avenue, West Englewood, Chicago, Illinois"), ("Agency", "Chicago Police Department; reviewed by the Civilian Office of Police Accountability (COPA)"),
            ("Outcome", "Officer Ella French, 29, was killed; Officer Carlos Yanez Jr. survived; Emonte Morgan was convicted of her murder and sentenced to life without parole")],
  "story": [
   "At about 9:06 p.m. on August 7, 2021, three Chicago police officers stopped a small SUV near 63rd Street and Bell Avenue in West Englewood for an expired license plate. The officers asked everyone about guns; the answer from the car was no. A back-seat passenger would not put down his phone. When the driver broke away and ran, Officer Joshua Blas chased him down Bell Avenue and heard the shots behind him. Within three minutes, two officers had been shot.",
   "Our video uses the record COPA released in June 2026: the body cameras of Officers Ella French, Carlos Yanez Jr. and Joshua Blas, the responding officers' cameras, neighbors' cameras, ShotSpotter audio and the police radio. COPA found that Officer Blas's use of deadly force was objectively reasonable, necessary and proportional. The moment the officers were shot, any wound and any medical care are not shown.",
  ],
  "status": "Officer Ella French, 29, died that night. Officer Carlos Yanez Jr. survived with lasting injuries. On March 5, 2024, a jury convicted Emonte Morgan of the murder of Officer French and the attempted murder of Officers Yanez and Blas; in September 2024 he was sentenced to life in prison without parole. Eric Morgan pleaded guilty to gun and obstruction charges in October 2023 and was sentenced to seven years. Jamel Danzy, who bought the gun in Hammond, Indiana, as a straw purchaser, was sentenced to 30 months in federal prison.",
  "chapters": """0:00 Shots on 63rd Street
0:51 Part 1 - The Plate
3:21 Part 2 - The Phone
6:57 Part 3 - Ten One
7:48 Part 4 - 6320 South Bell
13:24 Part 5 - Nine Thirty
14:09 Part 6 - The Gun
14:59 Part 7 - What Went Right
15:42 Part 8 - After""",
  "sources": ["Civilian Office of Police Accountability (COPA), log 2021-0003097: Final Summary Report (approved May 30, 2023), body-worn camera video, third-party business and residence video, OEMC police radio, ShotSpotter audio, Chicago Police Department reports, COPA press release of June 17, 2026",
              "Court outcomes as reported by ABC7 Chicago, WTTW News, the Chicago Sun-Times, WBEZ and NBC 5 Chicago",
              "The straw purchase case as reported by WTTW News and NBC 5 Chicago and announced by the U.S. Attorney's Office for the Northern District of Illinois"],
  "links": [],
 },
 {
  "slug": "memphis-officer-shot-traffic-stop-manhunt-2026",
  "vid": "TtclM5BsBqQ", "len": "18:12",
  "title": "Memphis: Officer Oscar Torres-Molina Shot at a Traffic Stop, the Manhunt and the Bodycam (February 26, 2026)",
  "short": "He Shot a Memphis Cop in the Face. The Bodycam Shows What Happened Next",
  "meta": "Memphis, February 26, 2026: Officer Oscar Torres-Molina was shot at a traffic stop in Parkway Village, and a manhunt crossed Tennessee and Arkansas. His body camera, police radio, US Marshals and the courtroom.",
  "facts": [("Date", "February 26, 2026"), ("Place", "Parkway Village, Memphis, Tennessee"), ("Agency", "Memphis Police Department; manhunt with the TBI, state troopers, the Memphis Safe Task Force and the US Marshals"),
            ("Outcome", "Officer Torres-Molina survived; the man charged is presumed innocent and the case had not gone to trial when the video was made")],
  "story": [
   "On February 26, 2026, a Memphis police officer pulled over a white Nissan Maxima in Parkway Village. He found a gun on the driver, took it, and put it back in the car. He never saw the second one. One shot later, Officer Oscar Torres-Molina was on the ground and the man in the safety vest was gone.",
   "Memphis police, the Tennessee Bureau of Investigation, state troopers, the federal Memphis Safe Task Force and the US Marshals went looking for him across Tennessee and Arkansas. Our video tells the whole story through the officer's own body camera, the police radio, the US Marshals, the neighbors, the police union, the courtroom and the district attorney.",
  ],
  "status": "Officer Oscar Torres-Molina survived. The man charged in this shooting is presumed innocent unless proven guilty in court; the case had not gone to trial when the video was made (November 2026).",
  "chapters": """0:00 "Was it always scratched off like that?"
1:29 The Stop
4:26 The First Night
8:01 Nowhere
11:29 The Attic
14:30 The Video
17:05 Where It Stands""",
  "sources": ["Memphis Police Department public statements and body-worn camera video (released May 12, 2026)",
              "US Marshals Service, Western District of Tennessee; Tennessee Bureau of Investigation; Shelby County District Attorney's Office",
              "Reporting by WMC Action News 5, WREG News Channel 3, ABC24 Memphis, FOX13 Memphis, WSMV 4, WKRN News 2, KSLA News 12, the Commercial Appeal and Police1"],
  "links": [],
 },
 {
  "slug": "superior-wisconsin-officer-shot-three-times-2025",
  "vid": "egHyVrlc9PI", "len": "19:02",
  "title": "Superior, Wisconsin: Officer Shot Three Times at a Traffic Stop, Van Crashes Into a School, the Bodycam (December 7, 2025)",
  "short": "He Shot an Officer Three Times. The Bodycam Shows What Happened Next",
  "meta": "Superior, Wisconsin, December 7, 2025: an officer was shot three times at a traffic stop and one round knocked out her radio. Bodycam, squad camera, 911 and school video of the van that crashed into Superior Middle School.",
  "facts": [("Date", "December 7, 2025"), ("Place", "Superior, Wisconsin"), ("Agency", "Superior Police Department"),
            ("Outcome", "The officer survived; Dylan Wallace, 28, is charged and presumed innocent; no trial date had been reported when the video was made")],
  "story": [
   "A Superior, Wisconsin police officer was shot three times at a traffic stop on December 7, 2025, and one round knocked out her radio, so nobody heard her call for help. Police say she returned fire, and a second officer, Ben Olson, ran toward the shots on foot.",
   "Our video uses the police body camera, the squad camera, the 911 and dispatch audio and the school surveillance video released by the Superior Police Department on January 29, 2026. It shows the stop, the gunfire, the snowbank crash and the van that crashed into Superior Middle School, where the accused stayed in a classroom for about four hours before he walked out and surrendered.",
  ],
  "status": "Dylan Wallace, 28, is charged with attempted first-degree intentional homicide, strangulation and suffocation, firing a gun in a school zone and criminal damage to property. He is presumed innocent; no trial date had been reported when the video was made.",
  "chapters": """0:00 Officer shot at a traffic stop - the dash cam
2:03 The snowbank crash, the 911 call and the dispatch
6:09 The traffic stop on her bodycam
10:05 The van at Superior Middle School
12:34 Four hours inside the school
14:15 The charges against Dylan Wallace""",
  "sources": ["Superior Police Department critical incident briefing and video release (January 29, 2026, narrated by Sgt. Bradley Jago)",
              "December 7, 2025 news conference (Mayor Jim Paine, Chief Paul Winterscheidt)",
              "The criminal complaint as reported by the Superior Telegram, FOX 9, FOX 21 and Northern News Now; WCCO, WFRV"],
  "links": [],
 },
 {
  "slug": "boyd-minnesota-swat-farm-standoff-2024",
  "vid": "8uVtMK8cuGY", "len": "20:29",
  "title": "Boyd, Minnesota: SWAT Team Fired On During a Farm Standoff, the Bodycam and Drone (September 14, 2024)",
  "short": "He Shot at a SWAT Team. The Bodycam Shows What Happened Next",
  "meta": "Boyd, Minnesota, September 14-15, 2024: a welfare check became an all-night farm standoff. He fired at the SWAT team on the stairs and at an armored vehicle. SWAT bodycam, squad cameras, radio and thermal drone.",
  "facts": [("Date", "September 14-15, 2024"), ("Place", "A farm near Boyd, Yellow Medicine County, Minnesota"), ("Agency", "Yellow Medicine County Sheriff's Office; reviewed by the Minnesota Bureau of Criminal Apprehension"),
            ("Outcome", "No officer was hurt; Kasey Paul Willander, 27, survived, pleaded guilty to attempted first-degree murder of a peace officer and was sentenced to 210 months")],
  "story": [
   "On Saturday, September 14, 2024, a relative asked the Yellow Medicine County Sheriff's Office in Minnesota to check on a 27-year-old man. By evening he was on a farm near Boyd with a long gun, two people were locked inside the house, and he had walked into the attached garage. At 11:47 PM he fired from the second floor at the SWAT team on the stairs. At 6:17 the next morning he came out of the garage and fired at an armored vehicle with five officers inside.",
   "Our video uses the record released by the sheriff's office: the SWAT body cameras inside the house, the squad car cameras, the police radio and loudspeaker on the roads around it, the sheriff's drone with its thermal camera, and the body cameras of the deputies at the armored vehicle. The BCA says eight officers used force: two fired guns and six fired less-lethal and pepper-ball rounds.",
  ],
  "status": "No officer was hurt. Kasey Paul Willander, 27, of Clarkfield, was hit, given first aid and flown to Hennepin County Medical Center; he survived. He was charged with five counts of attempted first-degree murder of a peace officer and other counts. On May 21, 2025 he pleaded guilty to one count of attempted first-degree murder of a peace officer; the other counts were dismissed. On June 25, 2025 he was sentenced to 210 months in prison.",
  "chapters": """0:00 Cold open: shots on the second floor
1:26 Part 1 - A Welfare Check
5:04 Part 2 - The Stairs
14:29 Part 3 - The Long Night
15:14 Part 4 - Six Sixteen
18:28 Part 5 - What the Records Show
19:41 Part 6 - The Deal""",
  "sources": ["Yellow Medicine County Sheriff's Office: body-worn camera, squad car and drone video released to the public",
              "Yellow Medicine County District Court record, case 87-CR-24-362, and the criminal complaint",
              "Minnesota Bureau of Criminal Apprehension announcement on the use of force",
              "Reports by KSTP, MPR News, WCCO, FOX 9, Marshall Radio and the Marshall Independent"],
  "links": [],
 },
]

e = html.escape


def secs(t):
    p = [int(x) for x in t.split(":")]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def head(title, desc, url, img, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#101b30">
<link rel="icon" href="/img/stamp.png">
<link rel="preload" href="/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/home.css?v=202612301700">
{extra}</head>
<body>

<header class="top">
  <a class="brand" href="/"><img src="/img/stamp.png" alt="" width="48" height="48"><span>The Evidence Room Files</span></a>
  <nav aria-label="Main">
    <a href="/">Home</a>
    <a href="/cases/">Case files</a>
    <a href="/#shop">Shop</a>
    <a class="yt" href="{YT}" rel="noopener">YouTube</a>
  </nav>
</header>
"""


SIGNUP = """<section class="signup" hidden>
  <div class="wrap signup-grid">
    <div>
      <h2>Get the next case by email</h2>
      <p>One short email a week with the newest case. Free. Unsubscribe with one click.</p>
    </div>
    <form>
      <label>Your email<input name="email" type="email" autocomplete="email" maxlength="150" required></label>
      <button class="btn" type="submit">Send me the next case</button>
      <p class="state" role="status" aria-live="polite"></p>
      <p class="fine">We use your address only for this email. Sign-ups are handled by MailerLite.</p>
    </form>
  </div>
</section>
"""

FOOT = f"""
<footer>
  <div class="wrap">
    <p class="fnav"><a href="/">Home</a><a href="/cases/">Case files</a><a href="/#shop">Shop</a><a href="{YT}" rel="noopener">YouTube</a><a href="https://www.facebook.com/evidenceroomfiles" rel="noopener">Facebook</a></p>
    <p>&copy; 2026 The Evidence Room Files. Our case files are told from public records: released video, 911 calls, radio, reports and court records. A person who has not been convicted is only charged or accused.</p>
    <p>This page uses no cookies and does not track you. A video loads from YouTube only when you press play.</p>
  </div>
</footer>
<script src="/case.js?v=202612301500"></script>
<script src="/signup.js?v=202612301800"></script>
</body>
</html>
"""


def case_page(c, others):
    url = f"{SITE}/case/{c['slug']}/"
    img = f"{SITE}/img/v/{c['vid']}.webp"
    watch = f"https://www.youtube.com/watch?v={c['vid']}"
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["meta"],
          "image": img, "dateModified": UPDATED, "mainEntityOfPage": url,
          "author": {"@type": "Organization", "name": "The Evidence Room Files", "url": SITE},
          "publisher": {"@type": "Organization", "name": "The Evidence Room Files", "logo": {"@type": "ImageObject", "url": f"{SITE}/img/stamp.png"}}}
    out = [head(c["title"] + " | The Evidence Room Files", c["meta"], url, img,
                f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')]
    out.append('<main class="case">\n<div class="wrap narrowish">\n')
    out.append('<p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/cases/">Case files</a></p>\n')
    out.append(f'<h1>{e(c["title"])}</h1>\n')
    out.append('<dl class="facts">' + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["facts"]) + "</dl>\n")
    out.append(f'''<div class="player" data-vid="{c['vid']}">
  <button type="button" class="poster" aria-label="Play the video: {e(c['short'])}">
    <img src="/img/v/{c['vid']}.webp" alt="" width="960" height="540"><b class="playbig" aria-hidden="true"></b><i class="len">{c['len']}</i>
  </button>
</div>
<p class="watch"><a class="btn" href="{watch}" rel="noopener">Watch on YouTube</a> <a class="btn ghost" href="{YT}?sub_confirmation=1" rel="noopener">Subscribe free</a> <span>The full case, {c['len']}, free.</span></p>
''')
    out.append("<h2>What happened</h2>\n" + "".join(f"<p>{e(p)}</p>\n" for p in c["story"]))
    out.append("<h2>Where the case stands</h2>\n" + f"<p>{e(c['status'])}</p>\n")
    out.append("<h2>In the video, minute by minute</h2>\n<ol class=\"chapters\">\n")
    for line in c["chapters"].strip().splitlines():
        t, name = line.split(" ", 1)
        out.append(f'<li><a href="{watch}&amp;t={secs(t)}s" rel="noopener"><time>{t}</time><span>{e(name)}</span></a></li>\n')
    out.append("</ol>\n")
    out.append("<h2>Sources</h2>\n<ul class=\"sources\">\n" + "".join(f"<li>{e(s)}</li>\n" for s in c["sources"]))
    out += [f'<li><a href="{u}" rel="noopener">{e(n)}</a></li>\n' for n, u in c["links"]]
    out.append("</ul>\n")
    out.append('''<aside class="plug">
  <img src="/img/book.jpg" alt="Book cover: Officers Under Fire" loading="lazy" width="150">
  <div>
    <h3>Read five more real cases</h3>
    <p><b>Officers Under Fire</b>: five real American police cases in large print, rebuilt from body cameras, 911 calls and court records.</p>
    <a class="btn ghost dark" href="/case-001/#book">See the book, $10</a>
  </div>
</aside>
''')
    out.append('<h2>More case files</h2>\n<ul class="grid small">\n')
    for o in others:
        out.append(f'<li><a href="/case/{o["slug"]}/"><span class="thumb"><img src="/img/v/{o["vid"]}.webp" alt="" loading="lazy" width="960" height="540"></span><strong>{e(o["short"])}</strong></a></li>\n')
    out.append("</ul>\n</div>\n</main>\n")
    out.append(SIGNUP)
    out.append(FOOT)
    return "".join(out)


def list_page():
    url = f"{SITE}/cases/"
    t = "Case files: real police shootings from the official record | The Evidence Room Files"
    d = "Every case told from released bodycam, 911 calls, dispatch radio and court records: what happened, where the case stands, and the sources."
    out = [head(t, d, url, f"{SITE}/img/share.jpg"), '<main class="case">\n<div class="wrap">\n']
    out.append('<p class="crumbs"><a href="/">Home</a> &rsaquo; Case files</p>\n<h1>Case files</h1>\n')
    out.append('<p class="lead">Each case file sums up one real case from the official record: what happened, where the case stands, and where the record comes from. The full story is in the video.</p>\n')
    out.append('<ul class="grid">\n')
    for c in CASES:
        place = dict(c["facts"])["Place"]
        out.append(f'<li><a href="/case/{c["slug"]}/"><span class="thumb"><img src="/img/v/{c["vid"]}.webp" alt="" loading="lazy" width="960" height="540"><i class="len">{c["len"]}</i></span><strong>{e(c["short"])}</strong><span class="sub">{e(place)} &middot; {e(dict(c["facts"])["Date"])}</span></a></li>\n')
    out.append("</ul>\n</div>\n</main>\n" + SIGNUP + FOOT)
    return "".join(out)


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for c in CASES:
        others = [o for o in CASES if o is not c][:3]
        d = os.path.join(root, "case", c["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(case_page(c, others))
    os.makedirs(os.path.join(root, "cases"), exist_ok=True)
    open(os.path.join(root, "cases", "index.html"), "w", encoding="utf-8", newline="\n").write(list_page())
    urls = ["/", "/cases/", "/case-001/"] + [f"/case/{c['slug']}/" for c in CASES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{UPDATED}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(root, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)
    open(os.path.join(root, "robots.txt"), "w", encoding="utf-8", newline="\n").write(
        f"User-agent: *\nDisallow: /_build/\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(CASES), "case pages")


main()
