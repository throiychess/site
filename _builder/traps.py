"""Trap library: one entry per trap page (/traps/<slug>/). Every line is checked with python-chess (and Stockfish when written).
Fields: slug, name, opening, side, short (YouTube id, optional), hook (one line), simple (plain words, no notation),
intro (with notation), moves (SAN), mate (False if the line doesn't end in mate), notes {ply: (LABEL, tag, text, marks)}, fix [..].
marks: "e4" = white ring, "!e4" = red ring."""

TRAPS = [
    dict(slug="scholars-mate", name="Scholar's Mate", opening="King's Pawn Opening", side="White sets it", short="LCSXV_yJs_U",
         hook="Queen and bishop gang up on f7. Mate in four moves, unless you defend first.",
         simple="White points the queen and a bishop at one weak square next to Black's king. If Black doesn't defend it, the queen takes it and it's checkmate in four moves. Block the queen first, then chase it away.",
         intro="After 1.e4 e5 2.Bc4 Nc6 3.Qh5 both the queen and the bishop attack f7, a square only Black's king defends. "
               "The natural 3…Nf6?? attacks the queen but ignores the threat, and 4.Qxf7# is mate.",
         moves="e4 e5 Bc4 Nc6 Qh5 Nf6 Qxf7#",
         notes={0: ("START", "", "The fastest trap in chess. Step through the moves."),
                3: ("THE AIM", "2.Bc4", "White's bishop aims at f7, the weakest square next to Black's king.", ["c4", "!f7"]),
                5: ("THE THREAT", "3.Qh5", "The queen joins in. Queen and bishop both hit f7.", ["h5", "c4", "!f7"]),
                6: ("THE BLUNDER", "3…Nf6??", "The knight attacks the queen. Natural, but it ignores f7.", ["!f7"]),
                7: ("CHECKMATE", "4.Qxf7#", "Queen takes f7, protected by the bishop. Checkmate in four moves.", ["f7", "!e8"])},
         fix=["After Qh5, defend first: block with g6 or protect f7 with Qe7.",
              "Once f7 is safe, develop your knights and make the white queen run.",
              "An early queen is a target, not a danger, as long as you defend first."]),
    dict(slug="legals-mate", name="Légal's Mate", opening="Philidor Defense", side="White sets it", short="paGdwe1cYmk",
         hook="White gives away the queen and mates in two. Almost 300 years old, and it still works.",
         simple="White seems to give away the queen for free. If Black grabs it, three small pieces trap the black king and it's checkmate two moves later. Don't take the queen: take the knight instead. You lose a pawn, not the game.",
         intro="After 1.e4 e5 2.Nf3 d6 3.Bc4 Bg4 the bishop pins the knight to the queen. After the lazy 4.Nc3 g6? White ignores the pin: "
               "5.Nxe5! Bxd1?? 6.Bxf7+ Ke7 7.Nd5# is mate. Better is 5…dxe5, losing only a pawn.",
         moves="e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5 Bxd1 Bxf7+ Ke7 Nd5#",
         notes={0: ("START", "", "A trap from the 1700s. Step through the moves."),
                6: ("THE PIN", "3…Bg4", "Black's bishop pins the knight to the queen. Moving the knight seems to lose the queen.", ["g4", "!f3"]),
                8: ("LAZY MOVE", "4…g6?", "Black relaxes and plays a slow move."),
                9: ("THE BAIT", "5.Nxe5!", "White ignores the pin and leaves the queen hanging.", ["e5", "!d1"]),
                10: ("THE BLUNDER", "5…Bxd1??", "Black grabs the queen. Now White's small pieces strike."),
                11: ("CHECK", "6.Bxf7+", "Bishop takes f7, check. The king has only one square.", ["f7", "!e8"]),
                13: ("CHECKMATE", "7.Nd5#", "Knight d5. Three small pieces checkmate the king.", ["d5", "e5", "f7", "!e7"])},
         fix=["Don't grab the queen. Take the knight with 5…dxe5 instead.",
              "You lose a pawn, not the game. A free queen is never free when your king is in danger."]),
    dict(slug="fried-liver-attack", name="Fried Liver Attack", opening="Italian Game", side="White sets it", short="WFRx-dXjOcc",
         hook="White gives up a knight on f7 and drags Black's king into the middle of the board.", mate=False,
         simple="White sacrifices a knight to pull Black's king out of its safe spot. The king ends up in the middle of the board, where every white piece can attack it. Avoid it: don't take back in the center, attack the bishop with your knight instead.",
         intro="In the Two Knights Defense (1.e4 e5 2.Nf3 Nc6 3.Bc4 Nf6) White plays 4.Ng5 and attacks f7. After 4…d5 5.exd5 the natural 5…Nxd5? "
               "allows 6.Nxf7! Kxf7 7.Qf3+ Ke6 8.Nc3 and Black's king is stuck in the center. The fix is 5…Na5!",
         moves="e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Nxd5 Nxf7 Kxf7 Qf3+ Ke6 Nc3",
         notes={0: ("START", "", "One of the most famous attacks in chess. Step through the moves."),
                6: ("OPENING", "3…Nf6", "Two Knights Defense. Black attacks the e4 pawn."),
                7: ("THE ATTACK", "4.Ng5", "The knight jumps to g5. With the bishop it attacks f7.", ["g5", "c4", "!f7"]),
                9: ("OPENING", "5.exd5", "White takes on d5."),
                10: ("THE MISTAKE", "5…Nxd5?", "Taking back with the knight looks natural. It's the mistake.", ["!d5"]),
                11: ("THE SACRIFICE", "6.Nxf7!", "White gives up the knight on f7.", ["f7"]),
                12: ("FORCED", "6…Kxf7", "The king takes and leaves its shelter.", ["!f7"]),
                13: ("CHECK", "7.Qf3+", "Queen f3, check, and it also attacks the knight on d5.", ["f3", "!f7", "!d5"]),
                14: ("KING WALK", "7…Ke6", "The king walks into the center to protect the knight.", ["!e6"]),
                15: ("THE ATTACK", "8.Nc3", "Every white piece joins in. Black's king is stuck in the middle.", ["c3", "!e6"])},
         fix=["Don't take back on d5 with the knight. Play 5…Na5! and attack the bishop.",
              "A king in the center is a target. Keep it behind its pawns."]),
    dict(slug="fishing-pole-trap", name="Fishing Pole Trap", opening="Ruy Lopez", side="Black sets it", short="G2pqyA0mXF0",
         hook="Black leaves a knight hanging on g4. Take it, and the h-file opens straight onto your king.",
         simple="Black leaves a knight hanging right next to White's king. If White takes it, a whole column opens up towards the king, and Black's queen and rook give checkmate in the corner. Kicking the knight away is fine. Taking it is not.",
         intro="The Fishing Pole Trap is a sneaky idea for Black in the Ruy Lopez (1.e4 e5 2.Nf3 Nc6 3.Bb5 Nf6 4.O-O Ng4). "
               "After 5.h3 h5! the knight on g4 is offered as bait. If White takes it with 6.hxg4??, the h-file opens "
               "and Black's queen and rook deliver mate on h1.",
         moves="e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5 hxg4 hxg4 Nh2 Qh4 f3 g3 Rf2 Nd4 Kf1 gxh2 Ke1 h1=Q+ Bf1 Qxf1+ Kxf1 Qh1#",
         notes={0: ("START", "", "The Fishing Pole starts from a normal Ruy Lopez. Step through the moves."),
                6: ("OPENING", "3…Nf6", "A normal Ruy Lopez. Nothing special yet."),
                7: ("OPENING", "4.O-O", "White castles. The king goes to g1."),
                8: ("OPENING", "4…Ng4", "Black's knight jumps to g4. It looks silly, and that is the point."),
                9: ("THE KICK", "5.h3", "White kicks the knight. A good move, as long as White doesn't take it later.", ["h3"]),
                10: ("THE BAIT", "5…h5!", "Black ignores the threat and leaves the knight. That's the bait.", ["!g4"]),
                11: ("THE BLUNDER", "6.hxg4??", "A free knight? Taking it is the real blunder.", ["!g4"]),
                12: ("THE OPEN FILE", "6…hxg4", "The h-file is open. The rook on h8 now aims at the king.", ["h8", "!g1"]),
                13: ("THE OPEN FILE", "7.Nh2", "The knight runs away from g4's pawn."),
                14: ("MATE THREAT", "7…Qh4!", "Queen and rook are lined up on the h-file. Qh1 mate is coming.", ["h4", "h8"]),
                15: ("MATE THREAT", "8.f3", "White makes room so the king can escape via f2."),
                16: ("MATE THREAT", "8…g3!", "g3 locks the king in. Now only Rf2 or Re1 stop mate in one, and they only delay it.", ["g3", "!g1"]),
                17: ("NO WAY OUT", "9.Rf2", "The rook covers f2. Black keeps piling on."),
                26: ("CHECKMATE", "13…Qh1#", "The king tried to run, but the attack is too strong. Checkmate on h1.", ["!f1", "h1"])},
         fix=["If the knight is left hanging after …h5, don't take it. The open h-file is worth more than a knight.",
              "Kicking the knight with h3 is fine. The mistake comes one move later.",
              "Your king hides behind f2, g2 and h2. Keep them home and keep developing.",
              "As Black it is a cheeky blitz trick. It only works if they bite, so don't count on it."]),
    dict(slug="petrov-trap", name="Petrov Trap", opening="Petrov Defense", side="White sets it", short="KA_x11CO7Gg",
         hook="Copy White's moves in the Petrov and one knight jump wins your queen.", mate=False,
         simple="Black copies White's moves, and that is the problem. White's queen and Black's king end up on the same line, so one knight jump gives check and attacks Black's queen at the same time. Kick the knight away first, then take back your pawn.",
         intro="After 1.e4 e5 2.Nf3 Nf6 3.Nxe5 copying with 3…Nxe4? is risky: 4.Qe2! pins the knight. If it runs with 4…Nf6?? then 5.Nc6+ "
               "is a discovered check that also attacks the queen. The fix is 3…d6 first, then take on e4.",
         moves="e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2 Nf6 Nc6+ Qe7 Nxe7 Bxe7",
         notes={0: ("START", "", "A trap that punishes copying. Step through the moves."),
                4: ("OPENING", "2…Nf6", "The Petrov Defense: Black copies White."),
                5: ("OPENING", "3.Nxe5", "White takes the e5 pawn."),
                6: ("THE MISTAKE", "3…Nxe4?", "Black copies again and takes e4.", ["!e4"]),
                7: ("THE PIN", "4.Qe2!", "The queen attacks the knight and lines up with Black's king.", ["e2", "!e4", "!e8"]),
                8: ("THE BLUNDER", "4…Nf6??", "The knight runs away and opens the line to the king."),
                9: ("DISCOVERED CHECK", "5.Nc6+", "The knight jumps away: check from the queen, and the knight attacks Black's queen.", ["c6", "e2", "!d8", "!e8"]),
                11: ("QUEEN LOST", "6.Nxe7", "Black has to block the check, and White wins the queen.", ["e7"])},
         fix=["Play 3…d6 first. Kick the knight, then take on e4.",
              "Copying your opponent is not a plan. Check what their pieces can do."]),
    dict(slug="blackburne-shilling-gambit", name="Blackburne Shilling Gambit", opening="Italian Game", side="Black sets it", short="8AeTu3IDA3Y",
         hook="Black hangs a pawn on purpose. Grab it, get greedy, and it's mate on move seven.",
         simple="Black leaves a pawn hanging on purpose. If White grabs it and then goes for even more, Black's queen crashes in and a knight gives checkmate. Don't take the pawn: castle, or take Black's knight.",
         intro="After 1.e4 e5 2.Nf3 Nc6 3.Bc4 Nd4?! the e5 pawn is loose. 4.Nxe5? Qg5! hits the knight and g2, and after the greedy 5.Nxf7?? "
               "Qxg2 6.Rf1 Qxe4+ 7.Be2 Nf3# is mate. Simply 4.O-O or 4.Nxd4 is good for White.",
         moves="e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#",
         notes={0: ("START", "", "A cheeky trap with a famous name. Step through the moves."),
                6: ("THE BAIT", "3…Nd4?!", "The knight jumps to d4 and leaves the e5 pawn hanging.", ["d4", "!e5"]),
                7: ("THE GREED", "4.Nxe5?", "White grabs the pawn.", ["e5"]),
                8: ("COUNTERATTACK", "4…Qg5!", "The queen attacks the knight on e5 and the pawn on g2.", ["g5", "!e5", "!g2"]),
                9: ("THE BLUNDER", "5.Nxf7??", "White goes for more: queen and rook are both attacked. Too slow.", ["f7"]),
                10: ("ATTACK", "5…Qxg2", "Queen takes g2 and attacks the rook.", ["g2", "!h1"]),
                12: ("CHECK", "6…Qxe4+", "Queen takes e4, check.", ["e4", "!e1"]),
                13: ("BLOCK", "7.Be2", "The bishop blocks, and the king is boxed in."),
                14: ("CHECKMATE", "7…Nf3#", "Knight f3. Checkmate.", ["f3", "!e1"])},
         fix=["Don't take on e5. Castle, or take the knight on d4.",
              "If you did take and the queen comes to g5, don't grab more: castle (your king then covers g2) and give the knight back.",
              "A free pawn that opens lines to your king is not free."]),
    dict(slug="stafford-gambit", name="Stafford Gambit", opening="Petrov Defense", side="Black sets it", short="TsHaDaBUS-c",
         hook="Black gives away the queen on purpose. Take it, and it's mate in two.",
         simple="Black gives away the queen on purpose. If White takes it, Black's bishops and knight checkmate White's king two moves later. Before you grab a queen, check every check your opponent has.",
         intro="After 1.e4 e5 2.Nf3 Nf6 3.Nxe5 Nc6 4.Nxc6 dxc6 5.d3 Bc5 the bishop aims at f2. 6.Bg5?? looks active, but 6…Nxe4! 7.Bxd8 Bxf2+ 8.Ke2 Bg4# is mate. "
               "Simple development with Be2 and castling is good for White.",
         moves="e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5 Bg5 Nxe4 Bxd8 Bxf2+ Ke2 Bg4#",
         notes={0: ("START", "", "A famous blitz trap. Step through the moves."),
                6: ("THE GAMBIT", "3…Nc6", "Black gives up a pawn for fast development."),
                10: ("THE AIM", "5…Bc5", "The bishop aims straight at f2, next to White's king.", ["c5", "!f2"]),
                11: ("THE MISTAKE", "6.Bg5??", "White pins the knight and attacks the queen.", ["g5", "!d8"]),
                12: ("THE BAIT", "6…Nxe4!", "Black ignores the threat to the queen.", ["e4", "!d8"]),
                13: ("THE BLUNDER", "7.Bxd8??", "White takes the queen."),
                14: ("CHECK", "7…Bxf2+", "Bishop takes f2, check. The king must go to e2.", ["f2", "!e1"]),
                16: ("CHECKMATE", "8…Bg4#", "Bishop g4. Checkmate.", ["g4", "!e2"])},
         fix=["Don't play Bg5. Develop with Be2 and castle.",
              "Before you grab a queen, check every check.",
              "f2 is weak in the opening. Watch out for bishops aiming at it."]),
    dict(slug="halloween-gambit", name="Halloween Gambit", opening="Four Knights Game", side="White sets it", short="4ropXpWeCaI",
         hook="White gives away a knight on move four. Scary? Not if you know the one safe square.", mate=False,
         simple="White gives away a whole knight to chase Black's knights with pawns. One knight ends up with only one safe square: all the way back home. Every other square gets it captured. Then don't sit and wait: strike back in the center, give a pawn back and get your pieces out. You stay a piece up.",
         intro="After 1.e4 e5 2.Nf3 Nc6 3.Nc3 Nf6 White plays 4.Nxe5!?, a knight for a pawn. After 4…Nxe5 5.d4 Ng6 6.e5 the knight on f6 is attacked: "
               "Ne4, Nd5, Ng4 and Nh5 all get taken, so 6…Ng8 is the only good move. After 7.Bc4 Black strikes back with 7…d5! 8.Bxd5 N8e7 and is clearly better (Stockfish about -1.9).",
         moves="e4 e5 Nf3 Nc6 Nc3 Nf6 Nxe5 Nxe5 d4 Ng6 e5 Ng8 Bc4 d5 Bxd5 N8e7",
         notes={0: ("START", "", "A scary-looking gambit in the Four Knights. Step through the moves."),
                6: ("OPENING", "3…Nf6", "The Four Knights Game. Quiet so far."),
                7: ("THE GAMBIT", "4.Nxe5!?", "White gives away a knight for one pawn.", ["e5"]),
                8: ("THE GAMBIT", "4…Nxe5", "Black takes. Now White's pawns start chasing."),
                9: ("THE CHASE", "5.d4", "The pawn attacks the knight. The knight must run.", ["d4", "!e5"]),
                10: ("THE CHASE", "5…Ng6", "The knight runs to g6."),
                11: ("THE CATCH", "6.e5", "The other knight is attacked. Every square forward gets taken. Staying gets taken too.", ["e5", "!f6"]),
                12: ("THE CATCH", "6…Ng8!", "The only safe move: back home. Black is a knight up, but nothing is developed.", ["g8"]),
                13: ("THE RESULT", "7.Bc4", "White has a big center and the bishop aims at f7.", ["c4", "!f7"]),
                14: ("THE FIX", "7…d5!", "Strike back in the center. It attacks the bishop.", ["d5"]),
                15: ("THE FIX", "8.Bxd5", "White wins a pawn back…"),
                16: ("THE FIX", "8…N8e7", "…and Black develops. Black is still a piece up and clearly better.", ["e7"])},
         fix=["When the knight on f6 is attacked by the pawn, go back to g8. Every other square loses the knight.",
              "Then strike back with …d5. Give a pawn back and develop fast.",
              "Against any gambit: don't hold on to everything. Your extra piece wins in the end."]),
    dict(slug="englund-gambit", name="Englund Gambit", opening="Englund Gambit", side="Black sets it", short="dt8ljwSUCOM",
         hook="Black gives a pawn on move one. Chase the queen the wrong way and it's mate on your back rank.",
         simple="Black throws away a pawn on move one and brings the queen out early. If White chases the queen the wrong way, the row behind White's king is left empty, and the queen gives checkmate there. Develop your knight instead and keep that row covered.",
         intro="Black gives up a pawn and brings the queen out early to win it back. The queen then grabs the pawn on b2. "
               "If White chases it with the bishop on c3, Black pins that bishop and a few moves later the queen gives checkmate on c1. "
               "Moving the knight to c3 instead keeps everything safe. The full guide below shows it step by step.",
         moves="d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2 Bc3 Bb4 Qd2 Bxc3 Qxc3 Qc1#",
         notes={0: ("START", "", "A trap against 1.d4. Step through the moves."),
                2: ("THE GAMBIT", "1…e5", "Black gives away a pawn on move one.", ["e5"]),
                6: ("OPENING", "3…Qe7", "The queen comes out early to win the pawn back."),
                8: ("CHECK", "4…Qb4+", "Queen b4, check, and it also hits b2.", ["b4", "!b2"]),
                10: ("THE GRAB", "5…Qxb2", "The queen grabs b2 and attacks the rook.", ["b2", "!a1"]),
                11: ("THE BLUNDER", "6.Bc3??", "White attacks the queen, but leaves c1 unguarded.", ["c3", "!c1"]),
                12: ("THE PIN", "6…Bb4!", "Bishop b4. White's queen has to defend.", ["b4", "!c3"]),
                15: ("EMPTY BACK RANK", "8.Qxc3", "The queen takes back. Nothing guards c1 anymore.", ["!c1"]),
                16: ("CHECKMATE", "8…Qc1#", "Queen c1. Checkmate on the back rank.", ["c1", "!e1"])},
         fix=["After the queen takes b2, play Nc3, not Bc3.",
              "Keep your back rank covered when the enemy queen is close to it."],
         # Guide below the board: plain words, a board with arrows per step (g = good move, r = threat). Lines checked with Stockfish 17.1 (4 Nov 2026).
         title="Englund Gambit: the trap, the refutation and how to beat it",
         desc="How to beat the Englund Gambit, step by step on the board: take the pawn, bring your pieces out, and never attack the queen with your bishop on c3.",
         guide=[
             dict(h="Black gives away a pawn", board=dict(moves="d4 e5", arrows=["g:d4e5"]), p=[
                 "White moves the queen's pawn two squares. Black puts a pawn right next to it, where White can simply take it. That is the Englund Gambit: a free pawn on the very first move.",
                 "It is named after the Swedish player Fritz Englund."]),
             dict(h="Step 1: take the pawn", board=dict(moves="d4 e5 dxe5 Nc6", arrows=["r:c6e5", "g:g1f3"]), p=[
                 "Yes, take it. That is the best move. Black's knight now attacks your pawn.",
                 "Protect it by bringing your knight out (green arrow). Your pawn is safe and your knight is in the game."]),
             dict(h="Step 2: the queen comes out", board=dict(moves="d4 e5 dxe5 Nc6 Nf3 Qe7", arrows=["r:e7e5", "g:c1f4"]), p=[
                 "Black's queen joins the attack on your pawn. No need to worry. Keep bringing pieces out.",
                 "Your bishop goes to f4 and protects the pawn a second time."]),
             dict(h="Step 3: check! Block with the bishop", board=dict(moves="d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+", arrows=["r:b4e1", "r:b4f4", "r:b4b2", "g:f4d2"]), p=[
                 "The queen gives check, and at the same time it attacks your bishop and the pawn on b2.",
                 "Block the check with the bishop: back to d2 (green arrow). Now the check is gone and your bishop is safe.",
                 "Careful: if you block with a pawn or with your other knight, the queen just takes your bishop on f4."]),
             dict(h="Step 4: the queen grabs a pawn", board=dict(moves="d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2", arrows=["r:b2a1", "g:b1c3"]), p=[
                 "The queen takes the pawn on b2 and attacks your rook in the corner.",
                 "Play your knight to c3 (green arrow). Now your queen protects the rook, your back row is covered, and Black's queen is far from home. You are a pawn up and doing great."]),
             dict(h="The trap: don't chase the queen with your bishop", board=dict(moves="d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2 Bc3 Bb4", arrows=["r:b4c3", "r:b2c3"]), p=[
                 "Attacking the queen with the bishop on c3 looks smart. It is the mistake Black is waiting for.",
                 "Black's bishop comes to b4. Now your bishop is pinned: it can't move, because your king stands right behind it. Two black pieces attack it and you can't hold everything together. You lose material, and it can get even worse."]),
             dict(h="How the trap ends", board=dict(moves="d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2 Bc3 Bb4 Qd2 Bxc3 Qxc3 Qc1#", arrows=["r:c1e1"], rings=["!e1"]), p=[
                 "If White protects the bishop with the queen, Black takes on c3, White takes back, and the black queen jumps to c1. Checkmate: nothing guards White's back row.",
                 "The lesson: when the enemy queen is on your side of the board, keep your back row covered. The knight on c3 does exactly that."]),
         ],
         qa=[
             ("Should I take the pawn?", "Yes. Taking the pawn is the best answer. Then defend it with your pieces and remember the one trap."),
             ("What is the one thing to remember?", "When Black's queen takes the pawn on b2, move your knight to c3. Never attack the queen with your bishop on c3."),
             ("Is the Englund Gambit a good opening for Black?", "Not really. If White plays normal moves, White simply stays a pawn up. It only works as a surprise against someone who doesn't know the trap."),
         ]),
    dict(slug="elephant-trap", name="Elephant Trap", opening="Queen's Gambit Declined", side="Black sets it", short="jpo4V2DAxo8",
         hook="The d5 pawn looks free. Grab it and you lose a whole piece.", mate=False,
         simple="A pawn looks free because the knight defending it seems stuck. It isn't. If White grabs the pawn, Black gives the queen, wins it straight back with check and ends up a whole piece ahead. Count the pieces before you grab.",
         intro="After 1.d4 d5 2.c4 e6 3.Nc3 Nf6 4.Bg5 Nbd7 5.cxd5 exd5 the pawn on d5 looks loose because the knight on f6 is pinned. "
               "6.Nxd5?? Nxd5! 7.Bxd8 Bb4+ 8.Qd2 Bxd2+ 9.Kxd2 Kxd8 leaves Black a piece up. Simply 6.e3 is fine.",
         moves="d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5 Nxd5 Nxd5 Bxd8 Bb4+ Qd2 Bxd2+ Kxd2 Kxd8",
         notes={0: ("START", "", "A classic in the Queen's Gambit. Step through the moves."),
                7: ("THE PIN", "4.Bg5", "White pins the knight on f6 to the queen.", ["g5", "!f6", "!d8"]),
                8: ("THE SETUP", "4…Nbd7", "Black's other knight goes to d7.", ["d7"]),
                10: ("THE BAIT", "5…exd5", "The d5 pawn now looks loose.", ["!d5"]),
                11: ("THE GREED", "6.Nxd5??", "White grabs the pawn, trusting the pin.", ["d5"]),
                12: ("SURPRISE", "6…Nxd5!", "The pin isn't real. Black takes back and offers the queen.", ["d5", "!d8"]),
                13: ("QUEEN GRAB", "7.Bxd8", "White takes the queen…"),
                14: ("CHECK", "7…Bb4+", "…but bishop b4 is check. Only the queen can block.", ["b4", "!e1"]),
                16: ("QUEEN BACK", "8…Bxd2+", "Black wins the queen back, with check."),
                18: ("PIECE UP", "9…Kxd8", "The queens are gone and Black is a whole piece up.", ["d8"])},
         fix=["A pinned knight can still move if it wins something bigger. Check that first.",
              "Don't take on d5 here. Just develop with e3."]),
    dict(slug="lasker-trap", name="Lasker Trap", opening="Albin Counter-Gambit", side="Black sets it",
         hook="A pawn marches all the way and turns into a knight, with check.", mate=False,
         simple="Black pushes a pawn deep into White's position. If White grabs a bishop, that pawn keeps capturing, reaches the last row and turns into a knight with check. White's position falls apart. Bring your knight out early instead.",
         intro="After 1.d4 d5 2.c4 e5 3.dxe5 d4 the pawn on d4 cramps White. 4.e3? Bb4+ 5.Bd2 dxe3! 6.Bxb4?? exf2+ 7.Ke2 fxg1=N+! "
               "is a famous underpromotion. 4.Nf3 is the better move.",
         moves="d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3 Bxb4 exf2+ Ke2 fxg1=N+",
         notes={0: ("START", "", "A rare trap with a rare promotion. Step through the moves."),
                4: ("THE GAMBIT", "2…e5", "The Albin Counter-Gambit. Black offers a pawn.", ["e5"]),
                6: ("THE WEDGE", "3…d4", "The pawn pushes into White's half of the board.", ["d4"]),
                7: ("THE MISTAKE", "4.e3?", "White attacks the pawn. It's the first mistake.", ["e3"]),
                8: ("CHECK", "4…Bb4+", "Bishop b4, check.", ["b4", "!e1"]),
                9: ("BLOCK", "5.Bd2", "White blocks."),
                10: ("THE BAIT", "5…dxe3!", "Black ignores the bishop and takes on e3.", ["e3"]),
                11: ("THE BLUNDER", "6.Bxb4??", "White grabs the bishop."),
                12: ("CHECK", "6…exf2+", "Pawn takes f2, check. The king has to move.", ["f2", "!e1"]),
                14: ("UNDERPROMOTION", "7…fxg1=N+!", "The pawn becomes a knight, with check. Not a queen: a knight. White's position falls apart.", ["g1", "!e2"])},
         fix=["Play 4.Nf3 instead of e3.",
              "When an enemy pawn is that close to your king, deal with the pawn before you grab anything."]),
    dict(slug="siberian-trap", name="Siberian Trap", opening="Smith-Morra Gambit", side="Black sets it",
         hook="Queen and knight aim at h2. Kick the knight and it's mate in two.",
         simple="Black's queen and knight both aim at the square next to White's king. If White kicks the knight and then takes the bait, the only defender of that square disappears and the queen gives checkmate. Don't kick the knight. Keep developing, for example by attacking the queen with your other knight.",
         intro="In the Smith-Morra Gambit (1.e4 c5 2.d4 cxd4 3.c3 dxc3 4.Nxc3) Black sets up with …Qc7 and …Ng4, both aiming at h2. "
               "After 9.h3?? Nd4! the queen is attacked, and 10.Nxd4 Qh2# is mate. 9.Nb5 chases the queen away.",
         moves="e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4 h3 Nd4 Nxd4 Qh2#",
         notes={0: ("START", "", "A trap against the Smith-Morra Gambit. Step through the moves."),
                5: ("THE GAMBIT", "3.c3", "White offers pawns for fast development."),
                12: ("THE AIM", "6…Qc7", "Black's queen sits on c7 and aims at h2.", ["c7", "!h2"]),
                16: ("THE KNIGHT", "8…Ng4", "The knight jumps to g4. Queen and knight both aim at h2.", ["g4", "c7", "!h2"]),
                17: ("THE BLUNDER", "9.h3??", "White kicks the knight. It looks natural.", ["h3"]),
                18: ("THE BAIT", "9…Nd4!", "The other knight attacks White's queen.", ["d4", "!e2"]),
                19: ("NO DEFENDER", "10.Nxd4", "The knight on f3 takes, but it was the only defender of h2.", ["!h2"]),
                20: ("CHECKMATE", "10…Qh2#", "Queen h2. Checkmate.", ["h2", "!g1"])},
         fix=["Don't play h3. Nb5 (attacking the queen) or Rd1 keeps a good game.",
              "When two pieces aim at the square next to your king, keep its defender in place."]),
    dict(slug="froms-gambit", name="From's Gambit", opening="Bird's Opening", side="Black sets it",
         hook="Black gives away two pawns. Grab them carelessly and it's mate on move six.",
         simple="White opens with the f-pawn and Black gives away two pawns. With the f-pawn gone, the road from h4 to White's king is open. If White ignores it, the black queen checks on h4 and it's checkmate two moves later. Bring your knight to f3 first: it guards h4.",
         intro="After 1.f4 e5 2.fxe5 d6 3.exd6 Bxd6 the bishop aims at g3 and the queen can check on h4. "
               "The natural 4.Nc3?? allows 4…Qh4+ 5.g3 Qxg3+ 6.hxg3 Bxg3#. 4.Nf3! guards h4 and White keeps a good game.",
         moves="f4 e5 fxe5 d6 exd6 Bxd6 Nc3 Qh4+ g3 Qxg3+ hxg3 Bxg3#",
         notes={0: ("START", "", "A gambit from 1862. Step through the moves."),
                1: ("BIRD'S OPENING", "1.f4", "White opens with the f-pawn. That also opens the road from h4 to the king.", ["f4"]),
                2: ("THE GAMBIT", "1…e5!?", "From's Gambit. Black offers a pawn.", ["e5"]),
                4: ("SECOND PAWN", "2…d6", "Black gives a second pawn to open lines.", ["d6"]),
                6: ("THE AIM", "3…Bxd6", "The bishop aims at g3, and the queen can come to h4.", ["d6", "!g3"]),
                7: ("THE BLUNDER", "4.Nc3??", "A natural move, but nothing guards h4.", ["c3", "!h4"]),
                8: ("CHECK", "4…Qh4+", "Queen h4, check. White has only one move.", ["h4", "!e1"]),
                9: ("FORCED", "5.g3", "White has to block with the pawn.", ["g3"]),
                10: ("QUEEN TAKES", "5…Qxg3+", "The queen takes on g3, check.", ["g3", "!e1"]),
                11: ("FORCED", "6.hxg3", "The pawn has to take the queen."),
                12: ("CHECKMATE", "6…Bxg3#", "Bishop takes g3. Checkmate on move six.", ["g3", "!e1"])},
         fix=["Play 4.Nf3 first. The knight guards h4 and White keeps a good game.",
              "Before every move, ask where the enemy queen can check. Cover h4 first."]),
    dict(slug="kieninger-trap", name="Kieninger Trap", opening="Budapest Gambit", side="Black sets it",
         hook="Kick the bishop and grab it? Knight d3 is checkmate.",
         simple="Black gives a bishop check and puts the queen on the same line as White's king. If White kicks the bishop and then takes it, a knight jumps to d3 with checkmate. White's e-pawn can't take the knight, because the queen pins it to the king. Take the knight on e5 or play e3 first, and don't grab the bishop.",
         intro="In the Budapest Gambit (1.d4 Nf6 2.c4 e5 3.dxe5 Ng4) after 4.Nf3 Nc6 5.Bf4 Bb4+ 6.Nbd2 Qe7 7.a3 Black ignores the attack on the bishop: 7…Ngxe5! "
               "Now 8.axb4?? Nd3# is mate, because the e2-pawn is pinned by the queen. 8.Nxe5 or 8.e3 keeps a good game.",
         moves="d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4 Nd3#",
         notes={0: ("START", "", "A mating trap in the Budapest Gambit. Step through the moves."),
                4: ("THE GAMBIT", "2…e5", "The Budapest Gambit. Black offers a pawn.", ["e5"]),
                10: ("CHECK", "5…Bb4+", "Bishop b4, check.", ["b4", "!e1"]),
                12: ("THE QUEEN", "6…Qe7", "The queen comes to e7, on the same line as White's king.", ["e7", "!e1"]),
                13: ("THE KICK", "7.a3", "White kicks the bishop.", ["a3", "!b4"]),
                14: ("THE BAIT", "7…Ngxe5!", "Black ignores it and takes on e5. The bishop is left hanging.", ["e5", "!b4"]),
                15: ("THE BLUNDER", "8.axb4??", "White grabs the free bishop.", ["b4"]),
                16: ("CHECKMATE", "8…Nd3#", "Knight d3. The e-pawn can't take: the queen pins it to the king. Checkmate.", ["d3", "!e1", "!e2"])},
         fix=["Take the knight on e5 or play e3 first. After e3 your bishop on f1 covers d3.",
              "Don't grab the bishop on b4 while a black knight can jump to d3."]),
    dict(slug="noahs-ark-trap", name="Noah's Ark Trap", opening="Ruy Lopez", side="Black sets it", mate=False,
         hook="Win the pawn back with your queen and your bishop gets trapped.",
         simple="Black's pawns chase White's bishop back to b3. Then Black trades on d4. If White takes back with the queen, Black pushes the c-pawn twice: first the queen has to move, then the bishop on b3 has no square left. White gets at most two pawns for it. Don't take back with the queen.",
         intro="In the Ruy Lopez after 1.e4 e5 2.Nf3 Nc6 3.Bb5 a6 4.Ba4 d6 5.d4 b5 6.Bb3 Nxd4 7.Nxd4 exd4 the natural 8.Qxd4?? runs into 8…c5! "
               "9.Qd5 Be6 10.Qc6+ Bd7 11.Qd5 c4, and the bishop on b3 is trapped. 8.c3 or 8.Bd5 keeps a level game.",
         moves="e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4 Qxd4 c5 Qd5 Be6 Qc6+ Bd7 Qd5 c4",
         notes={0: ("START", "", "An old trap in the Ruy Lopez. Step through the moves."),
                5: ("THE RUY LOPEZ", "3.Bb5", "White's bishop goes to b5.", ["b5"]),
                10: ("THE CHASE", "5…b5", "Black's pawns chase the bishop: first a6, then b5.", ["b5", "a6"]),
                11: ("BACK TO B3", "6.Bb3", "The bishop goes back to b3.", ["b3"]),
                14: ("THE TRADE", "7…exd4", "Black trades knights and takes the d-pawn.", ["d4"]),
                15: ("THE MISTAKE", "8.Qxd4??", "White takes back with the queen.", ["d4"]),
                16: ("THE KICK", "8…c5!", "Pawn c5. The queen has to move.", ["c5", "!d4"]),
                19: ("CHECK", "10.Qc6+", "White tries a check.", ["c6"]),
                20: ("BLOCK", "10…Bd7", "Black blocks and kicks the queen again.", ["d7"]),
                22: ("TRAPPED", "11…c4", "Pawn c4. The bishop on b3 has no square left.", ["c4", "!b3"])},
         fix=["Don't take back on d4 with the queen. Play c3, or put the bishop on d5.",
              "A bishop with no escape square is a target. Give it a way out before the pawns arrive."]),
    dict(slug="damiano-defence", name="Damiano Defence", opening="Damiano Defence", side="White punishes it", mate=False,
         hook="A free knight on move three. Take it and your king gets dragged into the open.",
         simple="Black defends the e5 pawn with the f-pawn. White takes it anyway with the knight. If Black takes the knight, the queen checks: Black either loses the rook in the corner or the king gets dragged into the open. Don't take: bring the queen to e7 and win the pawn back. Better still, defend e5 with your knight from the start.",
         intro="After 1.e4 e5 2.Nf3 f6? 3.Nxe5! fxe5?? 4.Qh5+ Black is in trouble: 4…g6 5.Qxe5+ wins the rook on h8, and 4…Ke7 5.Qxe5+ Kf7 6.Bc4+ d5 7.Bxd5+ drags the king into the open. "
               "3…Qe7 is the best defence, and 2…Nc6 avoids it all.",
         moves="e4 e5 Nf3 f6 Nxe5 fxe5 Qh5+ Ke7 Qxe5+ Kf7 Bc4+ d5 Bxd5+ Kg6",
         notes={0: ("START", "", "A defence that a chess book from 1512 already warned against. Step through the moves."),
                4: ("THE MISTAKE", "2…f6?", "Black defends e5 with the f-pawn. It opens the line to the king.", ["f6"]),
                5: ("THE SACRIFICE", "3.Nxe5!", "White takes anyway.", ["e5"]),
                6: ("THE GREED", "3…fxe5??", "Black takes the free knight."),
                7: ("CHECK", "4.Qh5+", "Queen h5, check.", ["h5", "!e8"]),
                8: ("KING MOVES", "4…Ke7", "Blocking with g6 loses the rook: queen takes e5 with check, then takes h8.", ["e7"]),
                14: ("DRAGGED OUT", "7…Kg6", "The king is dragged into the open, and White's attack keeps going.", ["!g6"])},
         fix=["Don't take the knight. Play 3…Qe7 and win the pawn back.",
              "Even better: never play 2…f6. Defend e5 with your knight (2…Nc6)."]),
    dict(slug="mortimer-trap", name="Mortimer Trap", opening="Ruy Lopez", side="Black sets it", mate=False,
         hook="The e5 pawn looks free. Grab it and a queen check wins your knight.",
         simple="Black's knight steps back from c6, so the pawn on e5 looks free. If White grabs it, a pawn kicks the bishop and then the queen checks on a5, attacking the king and the knight at once. White loses the knight. Don't grab the pawn: just keep developing.",
         intro="In the Ruy Lopez after 1.e4 e5 2.Nf3 Nc6 3.Bb5 Nf6 4.d3 Black plays the odd-looking 4…Ne7. 5.Nxe5? c6! attacks the bishop, "
               "and after 6.Bc4 Qa5+ (a fork of king and knight) 7.Nc3 Qxe5 Black wins a piece. 5.Nc3 or 5.Bc4 keeps a normal game.",
         moves="e4 e5 Nf3 Nc6 Bb5 Nf6 d3 Ne7 Nxe5 c6 Bc4 Qa5+ Nc3 Qxe5",
         notes={0: ("START", "", "A quiet-looking trap in the Ruy Lopez. Step through the moves."),
                6: ("THE ATTACK", "3…Nf6", "Black's knight attacks the e4 pawn.", ["f6", "!e4"]),
                7: ("QUIET", "4.d3", "White protects e4.", ["d3"]),
                8: ("THE BAIT", "4…Ne7!?", "The knight steps back. Now nothing defends e5.", ["e7", "!e5"]),
                9: ("THE GREED", "5.Nxe5?", "White grabs the pawn.", ["e5"]),
                10: ("THE KICK", "5…c6!", "The pawn attacks the bishop.", ["c6", "!b5"]),
                11: ("RETREAT", "6.Bc4", "The bishop runs.", ["c4"]),
                12: ("THE FORK", "6…Qa5+", "Queen a5, check. It also attacks the knight on e5.", ["a5", "!e1", "!e5"]),
                14: ("PIECE UP", "7…Qxe5", "Black wins the knight.", ["e5"])},
         fix=["Don't take on e5. Keep developing: knight to c3 or bishop to c4 is fine.",
              "Before you grab a pawn, check if one queen check can hit your king and the grabbing piece together."]),
    dict(slug="london-system-trap", name="London System Trap", opening="London System", side="White sets it", mate=False,
         hook="The b2 pawn looks free. Grab it and White's knight takes on d5 with a double threat.",
         simple="In the London System the pawn on b2 is no longer protected by the bishop, so Black's queen goes after it. White simply develops the knight. If the queen takes b2, the knight takes the pawn on d5: it attacks the queen and c7, and a rook is coming to b1. Don't grab: develop with knight f6.",
         intro="After 1.d4 d5 2.Bf4 c5 3.e3 Qb6 4.Nc3 Qxb2? 5.Nxd5! the queen is in trouble: 5…Bf5 6.Rb1 Qxa2 7.Bb5+ Kd8 8.dxc5 wins for White, 5…Qxa1 6.Qxa1 and 5…Qb4+ 6.Nxb4 lose at once. "
               "4…Nf6 keeps Black in the game.",
         moves="d4 d5 Bf4 c5 e3 Qb6 Nc3 Qxb2 Nxd5 Bf5 Rb1 Qxa2 Bb5+ Kd8 dxc5",
         notes={0: ("START", "", "A trap in the most popular club opening. Step through the moves."),
                3: ("THE BISHOP", "2.Bf4", "White develops the bishop in front of the pawns. The b2 pawn is now unprotected.", ["f4", "!b2"]),
                6: ("THE TARGET", "3…Qb6", "The queen attacks b2.", ["b6", "!b2"]),
                7: ("QUIET", "4.Nc3", "White just develops and ignores the pawn.", ["c3"]),
                8: ("THE GREED", "4…Qxb2?", "Black takes the free pawn.", ["b2"]),
                9: ("THE BLOW", "5.Nxd5!", "The knight attacks the queen and c7, and the rook is coming to b1.", ["d5", "!b6", "!c7"]),
                11: ("THE RETREAT", "6.Rb1", "The queen has to take on a2 to stay alive.", ["b1"]),
                13: ("CHECK", "7.Bb5+", "Check, and the d-pawn is next.", ["b5", "!e8"]),
                15: ("CRUSHED", "8.dxc5", "White is far ahead.", ["c5"])},
         fix=["Don't take on b2. Play 4…Nf6 and keep developing.",
              "Before your queen takes a pawn, ask where she goes when the pieces come at her."]),
    dict(slug="magnus-smith-trap", name="Magnus Smith Trap", opening="Sicilian Defence", side="White sets it", mate=False,
         hook="The pawn on e5 looks free. Take it and White wins your queen.",
         simple="In this Sicilian the white bishop on c4 already eyes f7. After the knights trade, White plays e5, attacking a knight and the pawn on d6. If Black takes the pawn, the d-file opens between the queens: bishop takes f7 with check, the king has to take, and queen takes queen. No black rook can take back, because both are blocked by their own bishops. Don't take: play knight to g4 or knight to d7.",
         intro="After 1.e4 c5 2.Nf3 Nc6 3.d4 cxd4 4.Nxd4 Nf6 5.Nc3 d6 6.Bc4 g6 7.Nxc6 bxc6 8.e5! dxe5? 9.Bxf7+! Kxf7 10.Qxd8 wins the queen. "
               "8…Ng4 or 8…Nd7 keeps Black in the game. The trap is named after Magnus Smith, a three-time Canadian champion, although the same trap was in print almost thirty years before his 1911 article.",
         moves="e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 d6 Bc4 g6 Nxc6 bxc6 e5 dxe5 Bxf7+ Kxf7 Qxd8",
         notes={0: ("START", "", "A trap in the Sicilian Dragon. Step through the moves."),
                11: ("THE BISHOP", "6.Bc4", "The bishop already eyes the pawn on f7.", ["c4", "!f7"]),
                13: ("THE TRADE", "7.Nxc6", "The knights trade.", ["c6"]),
                15: ("THE PAWN", "8.e5", "It attacks the knight and the pawn on d6.", ["e5", "!f6", "!d6"]),
                16: ("THE GREED", "8…dxe5?", "Black takes the pawn. It looks natural.", ["e5"]),
                17: ("THE BLOW", "9.Bxf7+!", "Check. The d-file is open between the queens.", ["f7", "!e8", "!d8"]),
                18: ("FORCED", "9…Kxf7", "The king has to take.", ["f7"]),
                19: ("QUEEN LOST", "10.Qxd8", "No rook can take back: both are blocked by their own bishops.", ["d8"])},
         fix=["Don't take on e5. Play 8…Ng4 or 8…Nd7.",
              "Before you push or take a pawn, ask: what does it open?"]),
    dict(slug="caro-kann-smothered-mate", name="Caro-Kann Smothered Mate", opening="Caro-Kann Defence", side="White sets it", mate=True,
         hook="You're Black in the Caro-Kann and White plays queen e2. One natural move walks into mate in six.",
         simple="In the Caro-Kann Black trades a pawn and develops a knight to d7. If White then plays the quiet queen e2, the natural knight to f6 is a blunder: White's knight jumps to d6 and it's checkmate. Black's own pieces block every square around the king, and the e-pawn can't take the knight because the queen on e2 pins it. Play the other knight to f6, queen to c7 or knight to b6 instead.",
         intro="After 1.e4 c6 2.d4 d5 3.Nc3 dxe4 4.Nxe4 Nd7 5.Qe2 the natural 5…Ngf6?? loses at once to 6.Nd6#. "
               "The knight leaves e4, which opens the e-file, so the pawn on e7 is pinned to the king by the queen. The king has no free square. "
               "5…Ndf6 keeps Black in the game.",
         moves="e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2 Ngf6 Nd6#",
         notes={0: ("START", "", "A smothered mate in the Caro-Kann. Step through the moves."),
                2: ("OPENING", "1…c6", "The Caro-Kann Defence.", ["c6"]),
                7: ("THE TRADE", "4.Nxe4", "White's knight takes the pawn on e4.", ["e4"]),
                8: ("THE KNIGHT", "4…Nd7", "Black develops the knight to d7. It blocks Black's own queen and bishop.", ["d7"]),
                9: ("THE QUIET MOVE", "5.Qe2", "Looks harmless. The queen lines up behind the knight on e4.", ["e2", "e4", "!e7"]),
                10: ("THE BLUNDER", "5…Ngf6??", "The natural move. But the knight on e4 is attacked, and when it leaves, the e-file opens.", ["!f6"]),
                11: ("CHECKMATE", "6.Nd6#", "Check, and the e-pawn can't take: the queen on e2 pins it. Black's own pieces block every other square.", ["d6", "e2", "!e8"])},
         fix=["Play 5…Ndf6, 5…Qc7 or 5…Nb6 instead. The knight on e4 gets challenged and the king has air.",
              "Before the natural move, ask what it takes away from your own king."]),
    dict(slug="tennison-icbm-trap", name="ICBM Trap", opening="Tennison Gambit", side="White sets it", mate=False,
         title="ICBM Trap (Tennison Gambit): how to stop it",
         hook="One small pawn move, h6, and White wins the queen on move eight.",
         simple="In the Tennison Gambit White gives a pawn and sends the knight to g5. If Black chases it with the h-pawn, the knight takes on f7. After the king takes back, a bishop check on g6 clears the way and White's queen takes Black's queen. Stop it with bishop to f5 on move three, or pawn to e6 instead of h6.",
         intro="After 1.Nf3 d5 2.e4 dxe4 3.Ng5 Nf6 4.d3 exd3 5.Bxd3 the move 5…h6?? loses the queen: 6.Nxf7 Kxf7 7.Bg6+ and 8.Qxd8. "
               "5…e6 keeps Black a pawn up.",
         moves="Nf3 d5 e4 dxe4 Ng5 Nf6 d3 exd3 Bxd3 h6 Nxf7 Kxf7 Bg6+ Kxg6 Qxd8",
         notes={0: ("START", "", "The ICBM Trap. Step through the moves."),
                3: ("THE GAMBIT", "2.e4", "White offers a pawn.", ["e4"]),
                5: ("THE KNIGHT", "3.Ng5", "The knight attacks the pawn on e4.", ["g5", "e4"]),
                10: ("THE BLUNDER", "5…h6??", "It chases the knight, but the square g6 gets weaker.", ["!g6"]),
                11: ("THE SACRIFICE", "6.Nxf7!", "The knight takes on f7.", ["!f7"]),
                13: ("CHECK", "7.Bg6+", "The bishop steps aside with check, and White's queen now sees d8.", ["g6", "!d8"]),
                15: ("QUEEN LOST", "8.Qxd8", "White has the queen.", ["d8"])},
         fix=["Play 3…Bf5 early, or 5…e6 instead of 5…h6.",
              "Before you chase a piece with a pawn, ask which square the pawn stops guarding."]),
    dict(slug="owens-defence-trap", name="Owen's Defence Trap", opening="Owen's Defence", side="White sets it", mate=True,
         title="Owen's Defence Trap: mate on move 8 and how to avoid it",
         hook="Black attacks your rook. Four moves later it is mate.",
         simple="In Owen's Defence Black plays b6 and puts a bishop on b7. If Black then pushes the f-pawn to win your center pawn, you take it and let the bishop grab on g2. Your queen checks on h5, your pawn runs to h7, and your bishop gives mate on g6. With Black, keep the f-pawn at home and play e6.",
         intro="After 1.e4 b6 2.d4 Bb7 3.Bd3 the move 3…f5? allows 4.exf5 Bxg2 5.Qh5+ g6 6.fxg6. If now 6…Nf6??, then 7.gxh7+ Nxh5 8.Bg6#. "
               "3…e6 is calm and solid.",
         moves="e4 b6 d4 Bb7 Bd3 f5 exf5 Bxg2 Qh5+ g6 fxg6 Nf6 gxh7+ Nxh5 Bg6#",
         notes={0: ("START", "", "A trap in Owen's Defence. Step through the moves."),
                6: ("THE GREEDY MOVE", "3…f5?", "Black attacks the pawn on e4, but opens the way to the king.", ["f5", "!e8"]),
                8: ("THE BAIT", "4…Bxg2", "Black's bishop now attacks the rook.", ["g2", "!h1"]),
                9: ("CHECK", "5.Qh5+", "Black has only one move.", ["h5", "!e8"]),
                12: ("THE BLUNDER", "6…Nf6??", "The knight attacks the queen, but the king stays trapped.", ["!f6"]),
                13: ("CHECK", "7.gxh7+", "The pawn moves away and the queen gives check.", ["h5", "!e8"]),
                15: ("CHECKMATE", "8.Bg6#", "The bishop gives mate.", ["g6", "!e8"])},
         fix=["Play 3…e6 and leave the f-pawn at home.",
              "Before you grab material, look at the checks against your own king."]),
]

# ---------------------------------------------------------------------------------------------
# Step-by-step guides below the board (same format as the Englund entry above).
# Plain words, no engine numbers. Arrows: "g:" = a good move/idea for you, "r:" = a threat.
# "You" = the side that must avoid the trap; boards are shown from that side.
# Every green move and every claim was checked with Stockfish 17.1 (depth 18-20) on 5 Nov 2026.
GUIDES = {
    "scholars-mate": dict(
        title="Scholar's Mate: how to stop the 4-move checkmate",
        desc="How to stop Scholar's Mate, step by step on the board: see the threat on f7, defend first, then chase the queen away.",
        guide=[
            dict(h="White aims at f7", board=dict(moves="e4 e5 Bc4", arrows=["r:c4f7"]), p=[
                "White's bishop points at f7, the square next to your king. At the start only your king protects it."]),
            dict(h="The queen joins in", board=dict(moves="e4 e5 Bc4 Nc6 Qh5", arrows=["r:h5f7", "r:c4f7"]), p=[
                "Now the queen and the bishop both attack f7. If you don't defend it, the queen takes on f7 with checkmate."]),
            dict(h="The mistake", board=dict(moves="e4 e5 Bc4 Nc6 Qh5 Nf6 Qxf7#", rings=["!e8"]), p=[
                "Bringing the knight to f6 attacks the queen, so it feels active. But it does nothing for f7.",
                "The queen takes on f7, protected by the bishop, and your king can't take back. Checkmate."]),
            dict(h="The fix: defend first", board=dict(moves="e4 e5 Bc4 Nc6 Qh5", arrows=["g:g7g6", "g:d8e7"]), p=[
                "Block the queen's line with the pawn in front of your bishop (to g6), or protect f7 with your queen (to e7). Both are good moves."]),
            dict(h="Then make the queen run", board=dict(moves="e4 e5 Bc4 Nc6 Qh5 g6 Qf3 Nf6", arrows=["r:f3f7", "g:f8g7"]), p=[
                "After g6 the queen often comes back to f3 and aims at f7 again. Your knight on f6 blocks that line and develops at the same time.",
                "Now bring out your other pieces. Every time the queen has to move again, you win time."]),
        ],
        qa=[("How do I stop Scholar's Mate?", "When the queen and bishop both aim at f7, defend that square before you do anything else: pawn to g6 or queen to e7."),
            ("Is it bad for White to bring the queen out so early?", "If you defend correctly, yes. The queen gets chased around while you develop your pieces with every move.")]),
    "legals-mate": dict(
        title="Légal's Mate: the queen sacrifice trap and how to avoid it",
        desc="How Légal's Mate works and how to avoid it, step by step on the board: why the free queen is bait and which piece to take instead.",
        guide=[
            dict(h="Your bishop pins the knight", board=dict(moves="e4 e5 Nf3 d6 Bc4 Bg4", arrows=["y:g4d1"]), p=[
                "Your bishop stands in front of White's knight, with White's queen behind it. If the knight moves away, the queen seems to be yours."]),
            dict(h="The slow move", board=dict(moves="e4 e5 Nf3 d6 Bc4 Bg4 Nc3", arrows=["g:b8c6", "g:g8f6"]), p=[
                "Here a pawn move to g6 is too slow. Bring out a knight instead. That keeps the pawn on e5 protected and your pieces ready."]),
            dict(h="The bait", board=dict(moves="e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5", arrows=["r:e5f7", "r:c4f7"]), p=[
                "After the slow move, the knight jumps away anyway and takes your pawn. White's queen is left for you to take.",
                "Look at f7: the bishop and the knight both aim at it. That is the real threat."]),
            dict(h="Take the queen and it's mate", board=dict(moves="e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5 Bxd1 Bxf7+ Ke7 Nd5#", rings=["!e7"]), p=[
                "If you take the queen, the bishop checks on f7, your king has to go to e7, and the knight lands on d5. Checkmate with three small pieces."]),
            dict(h="The fix: take the knight", board=dict(moves="e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5", arrows=["g:d6e5"]), p=[
                "Take the knight with your pawn. White's queen then takes your bishop, so you end up a pawn down and White is better. That is still much better than getting mated."]),
        ],
        qa=[("Should I take the queen in Légal's Mate?", "No. Take the knight with your pawn instead. A free queen is never free when your king is in danger."),
            ("How do I avoid getting into this position?", "Don't play slow pawn moves while White's pieces aim at f7. Bring out your knights first.")]),
    "fried-liver-attack": dict(
        title="Fried Liver Attack: how to stop it as Black",
        desc="How to stop the Fried Liver Attack, step by step on the board: the move to play instead of taking back on d5, and why your king must stay home.",
        guide=[
            dict(h="The knight attacks f7", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5", arrows=["r:g5f7", "r:c4f7"]), p=[
                "White's knight jumps to g5. Together with the bishop it attacks f7, the square next to your king."]),
            dict(h="Block with the d-pawn", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5", arrows=["g:d7d5"]), p=[
                "Push the pawn in front of your queen two squares. It blocks the bishop's line to f7."]),
            dict(h="Don't take back with the knight", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5", arrows=["g:c6a5"]), p=[
                "White takes your pawn. Taking back with the knight looks natural, but it's the mistake.",
                "Move your other knight to a5 instead. It attacks the bishop, so White has to deal with that first."]),
            dict(h="What happens if you take back", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Nxd5 Nxf7 Kxf7 Qf3+", arrows=["r:f3f7", "r:f3d5"]), p=[
                "White gives up the knight on f7. Your king has to take it, and the queen gives check while attacking your knight on d5."]),
            dict(h="The king in the middle", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Nxd5 Nxf7 Kxf7 Qf3+ Ke6 Nc3", arrows=["r:c3d5", "r:c4d5", "r:f3d5"], rings=["!e6"]), p=[
                "Your king walks to e6 to protect the knight. Now every white piece joins in, and your king has no safe place to go."]),
        ],
        qa=[("What is the best answer to the Fried Liver Attack?", "Don't let it happen: after White takes on d5, move your knight from c6 to a5 and attack the bishop."),
            ("Is the knight sacrifice on f7 really that dangerous?", "Yes. Your king gets pulled into the middle of the board, where White's pieces can attack it from every side.")]),
    "fishing-pole-trap": dict(
        title="Fishing Pole Trap: how it works and how to avoid it",
        desc="How the Fishing Pole Trap works and how to avoid it, step by step on the board: why the knight on g4 is bait and what to play instead.",
        guide=[
            dict(h="A strange knight jump", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4", arrows=["g:h2h3"]), p=[
                "Black's knight jumps to g4. It looks odd. Kicking it with the h-pawn is a good move."]),
            dict(h="The bait", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5", rings=["!g4"]), p=[
                "Black doesn't move the knight. Instead the h-pawn comes forward too. The knight on g4 is now free to take, and that is the bait."]),
            dict(h="Don't take it", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5", arrows=["g:c2c3", "g:d2d4"]), p=[
                "Leave the knight alone and keep playing normal moves, like the c-pawn or d-pawn forward. You stay clearly better."]),
            dict(h="Take it and the h-file opens", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5 hxg4 hxg4 Nh2 Qh4", arrows=["r:h4h2", "r:h8h4"]), p=[
                "If you take the knight, Black takes back with the pawn and the h-file is open. The black queen and rook line up on it, aiming at your king."]),
            dict(h="How it ends", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5 hxg4 hxg4 Nh2 Qh4 f3 g3 Rf2 Nd4 Kf1 gxh2 Ke1 h1=Q+ Bf1 Qxf1+ Kxf1 Qh1#", rings=["!f1"]), p=[
                "Your king tries to run, but the attack is too strong. Checkmate on h1."]),
        ],
        qa=[("Is h3 a mistake against the Fishing Pole?", "No. Kicking the knight is fine. The mistake is taking the knight after Black pushes the h-pawn."),
            ("Why is the free knight bad to take?", "Taking it opens the h-file next to your king. Black's queen and rook use that open line to give checkmate.")]),
    "petrov-trap": dict(
        title="Petrov Trap: why copying White loses your queen",
        desc="How the Petrov Trap works and how to avoid it, step by step on the board: why you kick the knight first before taking on e4.",
        guide=[
            dict(h="Don't copy right away", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5", arrows=["g:d7d6"]), p=[
                "White takes your pawn. Taking White's pawn back with your knight looks fair, but it's risky.",
                "First kick White's knight with your d-pawn. Then take the pawn on e4."]),
            dict(h="If you copy: the queen comes to e2", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2", arrows=["r:e2e4"], rings=["!e8"]), p=[
                "The queen attacks your knight. Behind the knight stands your king."]),
            dict(h="Stay calm: block with your queen", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2", arrows=["g:d8e7"]), p=[
                "Put your queen on e7. White can take your knight, but after your d-pawn moves one square you win the knight on e5 back."]),
            dict(h="The blunder: the knight runs away", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2 Nf6 Nc6+", arrows=["r:e2e8", "r:c6d8"]), p=[
                "If your knight runs back, the line to your king opens. White's knight jumps to c6: check from the queen, and the knight attacks your queen. You lose the queen."]),
        ],
        qa=[("How do I avoid the Petrov Trap?", "After White takes your e5 pawn, play the d-pawn one square first. Take on e4 only after White's knight has moved back."),
            ("What if I already took on e4 and the queen comes to e2?", "Block with your queen on e7. Never move the knight away from the e-file.")]),
    "blackburne-shilling-gambit": dict(
        title="Blackburne Shilling Gambit: how to avoid the trap",
        desc="How to beat the Blackburne Shilling Gambit, step by step on the board: don't take the pawn, and what to do if you already did.",
        guide=[
            dict(h="A knight in the middle", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nd4", arrows=["g:e1g1", "g:f3d4"]), p=[
                "Black's knight jumps to d4 and leaves the pawn on e5 unprotected. Don't take it.",
                "Castle, or take the knight on d4. Both keep you better."]),
            dict(h="If you take the pawn", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5", arrows=["r:g5e5", "r:g5g2"]), p=[
                "Black's queen comes to g5. It attacks your knight and the pawn in front of your rook."]),
            dict(h="Don't grab more: castle", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5", arrows=["g:e1g1"]), p=[
                "Castle. Your king now protects that pawn. The queen takes your knight, so you give the piece back, but your king is safe."]),
            dict(h="The greedy move", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2", arrows=["r:g2h1"]), p=[
                "If your knight takes another pawn on f7, the queen takes your pawn and attacks your rook."]),
            dict(h="How it ends", board=dict(moves="e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#", rings=["!e1"]), p=[
                "The queen takes another pawn with check, your bishop blocks, and the knight jumps to f3. Checkmate."]),
        ],
        qa=[("Should I take the pawn on e5?", "No. Castle or take the knight on d4. The pawn is bait."),
            ("I took the pawn and the queen came to g5. What now?", "Castle right away and give the knight back. Don't take anything else.")]),
    "stafford-gambit": dict(
        title="Stafford Gambit: how to beat it and avoid the trap",
        desc="How to beat the Stafford Gambit, step by step on the board: which bishop move loses and which simple move keeps you a pawn up.",
        guide=[
            dict(h="Black gives a pawn", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nc6", arrows=["g:e5c6"]), p=[
                "Black leaves the pawn and brings out a knight. Taking that knight is fine: you stay a pawn up."]),
            dict(h="The bishop aims at f2", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5", arrows=["r:c5f2"]), p=[
                "Black's bishop points at f2, the square next to your king. Black's pieces come out fast and look for tricks."]),
            dict(h="The fix: develop and castle", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5", arrows=["g:f1e2"]), p=[
                "Bring your bishop to e2 and castle next. Simple moves keep your extra pawn and your king safe."]),
            dict(h="The mistake: pinning the knight", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5 Bg5 Nxe4", arrows=["r:c5f2"]), p=[
                "Bishop to g5 attacks the queen, so it feels strong. But Black takes your pawn on e4 and lets you have the queen."]),
            dict(h="Take the queen and it's mate", board=dict(moves="e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5 Bg5 Nxe4 Bxd8 Bxf2+ Ke2 Bg4#", rings=["!e2"]), p=[
                "The bishop takes on f2 with check, your king must go to e2, and the other bishop comes to g4. Checkmate."]),
        ],
        qa=[("How do I beat the Stafford Gambit?", "Take the pawn, take the knight, then develop calmly: bishop to e2 and castle."),
            ("Why is taking the queen bad here?", "Because Black gets checkmate first. Before you grab a queen, look at every check your opponent has.")]),
    "halloween-gambit": dict(
        title="Halloween Gambit: how to beat it as Black",
        desc="How to beat the Halloween Gambit, step by step on the board: take the knight, find the one safe square, then strike back.",
        guide=[
            dict(h="A free knight", board=dict(moves="e4 e5 Nf3 Nc6 Nc3 Nf6 Nxe5", arrows=["g:c6e5"]), p=[
                "White gives a knight for your pawn. Take it. You are a whole piece up."]),
            dict(h="The pawns chase your knights", board=dict(moves="e4 e5 Nf3 Nc6 Nc3 Nf6 Nxe5 Nxe5 d4 Ng6 e5", arrows=["r:e5f6"]), p=[
                "White's pawns push forward and attack your knights. Now the knight on f6 is attacked."]),
            dict(h="Go back home", board=dict(moves="e4 e5 Nf3 Nc6 Nc3 Nf6 Nxe5 Nxe5 d4 Ng6 e5", arrows=["g:f6g8"]), p=[
                "Every square forward gets taken. Move the knight back to g8. It looks passive, but it is the only safe move."]),
            dict(h="Strike back in the center", board=dict(moves="e4 e5 Nf3 Nc6 Nc3 Nf6 Nxe5 Nxe5 d4 Ng6 e5 Ng8 Bc4", arrows=["r:c4f7", "g:d7d5"]), p=[
                "White's bishop aims at f7. Push your d-pawn two squares: it blocks the bishop and attacks it."]),
            dict(h="You come out ahead", board=dict(moves="e4 e5 Nf3 Nc6 Nc3 Nf6 Nxe5 Nxe5 d4 Ng6 e5 Ng8 Bc4 d5 Bxd5 N8e7"), p=[
                "White wins a pawn back, but your knight comes out and you are still a piece up. Now develop and castle."]),
        ],
        qa=[("Should I take the knight in the Halloween Gambit?", "Yes. Take it and then defend calmly. A whole extra piece wins in the end."),
            ("What is the key move to remember?", "When the pawn attacks your knight on f6, move the knight back to g8.")]),
    "elephant-trap": dict(
        title="Elephant Trap: why the free d5 pawn loses a piece",
        desc="How the Elephant Trap works in the Queen's Gambit, step by step on the board: why the pinned knight can still move and what to play instead.",
        guide=[
            dict(h="Your bishop pins the knight", board=dict(moves="d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7", arrows=["y:g5d8"]), p=[
                "Your bishop stands in front of Black's knight on f6, with Black's queen behind it. It looks like that knight can't move."]),
            dict(h="The pawn looks free", board=dict(moves="d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5", rings=["!d5"]), p=[
                "After the pawn trade, the pawn on d5 seems to hang. Your knight could take it."]),
            dict(h="The fix: just develop", board=dict(moves="d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5", arrows=["g:e2e3"]), p=[
                "Play the e-pawn one square forward and keep developing. You keep a nice, safe position."]),
            dict(h="If you take: the surprise", board=dict(moves="d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5 Nxd5 Nxd5", arrows=["r:f8b4"]), p=[
                "Black takes back with the 'pinned' knight and leaves the queen for you. If you take it, the bishop comes to b4 with check."]),
            dict(h="Black wins a piece", board=dict(moves="d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5 Nxd5 Nxd5 Bxd8 Bb4+ Qd2 Bxd2+ Kxd2 Kxd8"), p=[
                "Your queen has to block the check, and Black takes it. The queens are gone and Black is a whole piece up."]),
        ],
        qa=[("Is the pinned knight really pinned?", "No. A pinned knight can still move if it wins something bigger. Here it wins your queen back with a check."),
            ("What should White play instead of taking on d5?", "Develop calmly with the e-pawn one square forward.")]),
    "lasker-trap": dict(
        title="Lasker Trap: the Albin Counter-Gambit trap and how to avoid it",
        desc="How the Lasker Trap works in the Albin Counter-Gambit, step by step on the board: the pawn that becomes a knight and the move to play instead.",
        guide=[
            dict(h="A pawn in your half of the board", board=dict(moves="d4 d5 c4 e5 dxe5 d4", arrows=["g:g1f3"]), p=[
                "Black gave a pawn and pushed the d-pawn into your half of the board. Bring your knight out to f3. That is the best move."]),
            dict(h="The mistake: attacking the pawn", board=dict(moves="d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3", arrows=["r:e3f2", "g:f2e3"]), p=[
                "After the e-pawn move and a check, Black takes on e3. Now the pawn threatens your f-pawn, right next to your king.",
                "Take that pawn with your f-pawn. Don't take the bishop."]),
            dict(h="Take the bishop and it falls apart", board=dict(moves="d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3 Bxb4 exf2+ Ke2 fxg1=N+", rings=["!e2"]), p=[
                "The pawn takes on f2 with check and then becomes a knight on g1, again with check. A knight, not a queen, because the check gives you no time.",
                "Black is winning material and your king is stuck in the middle."]),
        ],
        qa=[("How do I avoid the Lasker Trap?", "Bring your knight to f3 instead of pushing the e-pawn."),
            ("Why does Black promote to a knight?", "Because the knight gives check. White has no time to fight back, and Black wins more material.")]),
    "siberian-trap": dict(
        title="Siberian Trap: the Smith-Morra trap and how to avoid it",
        desc="How the Siberian Trap works in the Smith-Morra Gambit, step by step on the board: two pieces aim at h2, and the move that keeps you safe.",
        guide=[
            dict(h="Two pieces aim at h2", board=dict(moves="e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4", arrows=["r:c7h2", "r:g4h2"]), p=[
                "Black's queen and knight both aim at h2, next to your king. Your knight on f3 is the piece that keeps them out."]),
            dict(h="The fix: chase the queen", board=dict(moves="e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4", arrows=["g:c3b5"]), p=[
                "Jump with your other knight to b5 and attack the queen. Moving your rook to d1 is also good. What matters: don't kick the knight on g4."]),
            dict(h="The mistake: kicking the knight", board=dict(moves="e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4 h3 Nd4", arrows=["r:d4e2", "r:c7h2"]), p=[
                "If you kick the knight with the h-pawn, Black's other knight jumps to d4 and attacks your queen."]),
            dict(h="How it ends", board=dict(moves="e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4 h3 Nd4 Nxd4 Qh2#", rings=["!g1"]), p=[
                "If your knight takes on d4, nothing defends h2 anymore. The queen goes there: checkmate."]),
        ],
        qa=[("How do I avoid the Siberian Trap?", "When the queen and knight both aim at h2, don't kick the knight with the h-pawn. Attack the queen with your knight on b5 or bring a rook to d1 instead."),
            ("What is the lesson?", "When two enemy pieces aim at the square next to your king, keep the defender of that square where it is.")]),
    "froms-gambit": dict(
        title="From's Gambit: the Bird's Opening trap and how to avoid it",
        desc="How From's Gambit works against the Bird's Opening, step by step on the board: the queen check on h4 and the knight move that stops it.",
        guide=[
            dict(h="Two pawns, one open road", board=dict(moves="f4 e5 fxe5 d6 exd6 Bxd6", arrows=["r:d8h4", "r:d6g3"]), p=[
                "You took two pawns and Black took one back. But your f-pawn is gone, so the queen can check on h4, and the bishop aims at g3."]),
            dict(h="The fix: knight to f3", board=dict(moves="f4 e5 fxe5 d6 exd6 Bxd6", arrows=["g:g1f3"]), p=[
                "Bring your knight to f3. It guards h4, so the queen check is gone. You stay a pawn up with a good game."]),
            dict(h="The mistake: ignoring h4", board=dict(moves="f4 e5 fxe5 d6 exd6 Bxd6 Nc3 Qh4+", rings=["!e1"]), p=[
                "After knight c3 the queen checks on h4, and only the g-pawn can block.",
                "Pawn moves like d4 or e4 don't help either: the same queen check wins material."]),
            dict(h="How it ends", board=dict(moves="f4 e5 fxe5 d6 exd6 Bxd6 Nc3 Qh4+ g3 Qxg3+ hxg3 Bxg3#", rings=["!e1"]), p=[
                "The queen takes on g3, the pawn has to take back, and the bishop takes on g3. Checkmate on move six."]),
        ],
        qa=[("How do I avoid the From's Gambit trap?", "Play your knight to f3 on move four. It guards h4."),
            ("Who was Martin From?", "A Danish chess player (1828-1895). He played this gambit in Copenhagen in 1862, and it is named after him."),
            ("What is the lesson?", "Before every move, ask where the enemy queen can check. Cover h4 first.")]),
    "kieninger-trap": dict(
        title="Kieninger Trap: the Budapest Gambit mate and how to avoid it",
        desc="How the Kieninger Trap works in the Budapest Gambit, step by step on the board: the free bishop, the knight mate on d3 and the moves that keep you safe.",
        guide=[
            dict(h="Check, then the queen", board=dict(moves="d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 Qe7", arrows=["r:g4e5", "r:c6e5"]), p=[
                "Black's bishop checked on b4 and the queen came to e7, on the same line as your king. Both knights attack your pawn on e5."]),
            dict(h="The fix: take the knight or play e3", board=dict(moves="d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 Qe7 a3 Ngxe5", arrows=["g:f3e5", "g:e2e3"]), p=[
                "After your pawn move to a3, Black ignores the bishop and takes on e5. Take that knight with your knight, or play e3 so your bishop on f1 covers d3."]),
            dict(h="The mistake: grabbing the bishop", board=dict(moves="d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4 Nd3#", rings=["!e1", "!e2"]), p=[
                "If you take the bishop, the knight jumps to d3. It's check, and your e-pawn can't take it: the queen on e7 pins it to your king. Checkmate."]),
            dict(h="Same idea after the knight trade", board=dict(moves="d4 Nf6 c4 e5 dxe5 Ng4 Nf3 Nc6 Bf4 Bb4+ Nbd2 Qe7 a3 Ngxe5 Nxe5 Nxe5", arrows=["r:e5d3", "g:e2e3"]), p=[
                "After the knights trade, the bishop on b4 still looks free. It isn't: taking it allows the same mate on d3. Play e3 first."]),
        ],
        qa=[("How do I avoid the Kieninger Trap?", "Don't take the bishop on b4 while a black knight can jump to d3. Take the knight on e5 or play e3 first, so your bishop covers d3."),
            ("Why can't the e-pawn take the knight?", "Because the black queen on e7 pins it to your king. Moving the pawn would open the line to your king."),
            ("What is the lesson?", "Before you grab a free piece, look at every check your opponent has.")]),
    "noahs-ark-trap": dict(
        title="Noah's Ark Trap: the Ruy Lopez bishop trap and how to avoid it",
        desc="How Noah's Ark Trap works in the Ruy Lopez, step by step on the board: the pawns that trap the bishop on b3 and the moves to play instead.",
        guide=[
            dict(h="Pawns chase your bishop", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3", rings=["b3"]), p=[
                "Black's pawns pushed your bishop back to b3. Keep an eye on it: it is running out of squares."]),
            dict(h="The fix: don't take with the queen", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4", arrows=["g:c2c3", "g:b3d5"]), p=[
                "After the knight trade, Black's pawn sits on d4. Don't take it with your queen. Play c3, or move the bishop to d5, where it is active and safe."]),
            dict(h="The mistake: queen takes", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4 Qxd4 c5", arrows=["r:c5d4"]), p=[
                "Take with the queen and the c-pawn kicks it away. Black wins time for the next pawn move."]),
            dict(h="The bishop is trapped", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4 Qxd4 c5 Qd5 Be6 Qc6+ Bd7 Qd5 c4", rings=["!b3"]), p=[
                "After a few queen moves the pawn goes to c4. Your bishop on b3 has no safe square. The best you get is two pawns for it."]),
        ],
        qa=[("How do I avoid Noah's Ark Trap?", "After Black takes on d4, don't take back with your queen. Play c3 or bishop d5 instead."),
            ("What is the lesson?", "A bishop with no escape square is a target.")]),
    "damiano-defence": dict(
        title="Damiano Defence: why 2...f6 loses and what to play instead",
        desc="How White punishes the Damiano Defence, step by step on the board: the knight sacrifice on e5, the queen check and the moves Black should play.",
        guide=[
            dict(h="Defend e5 with your knight", board=dict(moves="e4 e5 Nf3", arrows=["r:f3e5", "g:b8c6"]), p=[
                "White's knight attacks your pawn on e5. Defend it with your knight. That is the best move."]),
            dict(h="The mistake: pawn to f6", board=dict(moves="e4 e5 Nf3 f6 Nxe5", arrows=["r:d1h5"]), p=[
                "Defending with the f-pawn looks safe, but it opens the line from h5 to your king. White simply takes on e5."]),
            dict(h="The fix: don't take, queen to e7", board=dict(moves="e4 e5 Nf3 f6 Nxe5", arrows=["g:d8e7"]), p=[
                "Don't take the knight. Bring your queen to e7: it attacks the knight and wins your pawn back. White stays better, but you are still in the game."]),
            dict(h="If you take: the queen check", board=dict(moves="e4 e5 Nf3 f6 Nxe5 fxe5 Qh5+", rings=["!e8"]), p=[
                "Take the knight and the queen checks on h5. Block with g6, and the queen takes e5 with check and then the rook in the corner.",
                "Move the king instead, and it gets dragged into the open."]),
        ],
        qa=[("Why is 2...f6 bad?", "It opens the line from h5 to your king and takes the best square from your knight. After 3.Nxe5 Black is already in trouble."),
            ("Why is it called the Damiano Defence?", "It is named after a chess book from 1512 that already warned against it."),
            ("What should Black play instead?", "Defend e5 with the knight: 2...Nc6.")]),
    "mortimer-trap": dict(
        title="Mortimer Trap: the Ruy Lopez knight trap and how to avoid it",
        desc="How the Mortimer Trap works in the Ruy Lopez, step by step on the board: the free pawn on e5, the queen fork on a5 and the moves to play instead.",
        guide=[
            dict(h="The pawn looks free", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 d3 Ne7", rings=["!e5"]), p=[
                "Black's knight went back to e7, so nothing defends the pawn on e5 anymore. That's the bait."]),
            dict(h="The fix: keep developing", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 d3 Ne7", arrows=["g:b1c3", "g:b5c4"]), p=[
                "Don't take the pawn. Bring your other knight to c3 or your bishop to c4 and play a normal game."]),
            dict(h="The mistake: grabbing e5", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 d3 Ne7 Nxe5 c6", arrows=["r:c6b5", "r:d8a5"]), p=[
                "Take the pawn and the c-pawn kicks your bishop. The queen is ready to check on a5."]),
            dict(h="The fork", board=dict(moves="e4 e5 Nf3 Nc6 Bb5 Nf6 d3 Ne7 Nxe5 c6 Bc4 Qa5+", arrows=["r:a5e1", "r:a5e5"]), p=[
                "After the bishop moves, the queen checks on a5 and attacks your knight at the same time. You block the check, and the queen takes the knight.",
                "Taking on f7 with the knight instead gets you only two pawns for it."]),
        ],
        qa=[("How do I avoid the Mortimer Trap?", "Don't take the pawn on e5 after the knight goes back to e7. Develop with knight c3 or bishop c4."),
            ("Why does the knight go back to e7?", "It sets the trap: e5 is left without a defender, and the way is clear for the pawn to c6 and the queen check on a5."),
            ("What is the lesson?", "Before you grab a pawn, check whether one queen move can attack your king and the grabbing piece together.")]),
    "london-system-trap": dict(
        title="London System Trap: why the b2 pawn is poisoned and what to play instead",
        desc="How the London System trap works, step by step on the board: the queen grabs b2, the knight takes on d5 and the moves Black should play instead.",
        guide=[
            dict(h="The pawn on b2 looks free", board=dict(moves="d4 d5 Bf4 c5 e3 Qb6 Nc3", rings=["!b2"]), p=[
                "After Bf4 nothing protects the b2 pawn, and your queen attacks it. That's the bait."]),
            dict(h="The fix: just develop", board=dict(moves="d4 d5 Bf4 c5 e3 Qb6 Nc3", arrows=["g:g8f6"]), p=[
                "Don't take. Play knight f6 and keep developing. Your queen can come back later."]),
            dict(h="The mistake: queen takes b2", board=dict(moves="d4 d5 Bf4 c5 e3 Qb6 Nc3 Qxb2 Nxd5", arrows=["r:d5b6", "r:d5c7", "r:a1b1"]), p=[
                "After the knight takes on d5 your queen is attacked, c7 is attacked and a rook is coming to b1."]),
            dict(h="Other tries lose fast", board=dict(moves="d4 d5 Bf4 c5 e3 Qb6 Nc3 Qxb2 Nxd5 Bf5 Rb1 Qxa2 Bb5+ Kd8 dxc5", rings=["!d8"]), p=[
                "Bishop f5 gets you a few more moves, but Bb5+ and dxc5 break your position. Queen takes a1 loses the queen for a rook, and Qb4+ loses it to the knight."]),
        ],
        qa=[("How do I avoid the London System trap?", "Don't take the pawn on b2 with your queen. Play 4...Nf6 and develop."),
            ("Why is it called the London System?", "It became famous at the London 1922 tournament, where it appeared in several games (Capablanca, Alekhine and Rubinstein all played it)."),
            ("What is the lesson?", "Before your queen takes a pawn, ask where she goes when the pieces come at her.")]),
    "magnus-smith-trap": dict(
        title="Magnus Smith Trap: why the pawn on e5 costs you your queen",
        desc="How the Magnus Smith Trap works in the Sicilian, step by step on the board: the free pawn on e5, the bishop check on f7 and the moves Black should play instead.",
        guide=[
            dict(h="The pawn on e5 looks free", board=dict(moves="e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 d6 Bc4 g6 Nxc6 bxc6 e5", rings=["!e5"], arrows=["r:e5f6", "r:e5d6"]), p=[
                "After the knights trade, White plays e5. It attacks your knight on f6 and the pawn on d6. Taking the pawn looks natural."]),
            dict(h="The fix: don't take", board=dict(moves="e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 d6 Bc4 g6 Nxc6 bxc6 e5", arrows=["g:f6g4", "g:f6d7"]), p=[
                "Move the knight instead: knight to g4 or knight to d7. You stay in the game."]),
            dict(h="The mistake: pawn takes e5", board=dict(moves="e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 d6 Bc4 g6 Nxc6 bxc6 e5 dxe5 Bxf7+", arrows=["r:f7e8", "r:d1d8"]), p=[
                "Now the d-file is open between the two queens, and the bishop on c4 takes f7 with check."]),
            dict(h="Why no rook takes back", board=dict(moves="e4 c5 Nf3 Nc6 d4 cxd4 Nxd4 Nf6 Nc3 d6 Bc4 g6 Nxc6 bxc6 e5 dxe5 Bxf7+ Kxf7 Qxd8", rings=["!d8", "!c8", "!f8"]), p=[
                "The king has to take, and then queen takes queen. Both black rooks are blocked by their own bishops, so nothing can take back."]),
        ],
        qa=[("How do I avoid the Magnus Smith Trap?", "Don't take the pawn on e5. Play 8...Ng4 or 8...Nd7."),
            ("Who was Magnus Smith?", "A three-time Canadian champion. The trap carries his name, although the same trap was in print almost thirty years before his 1911 article."),
            ("What is the lesson?", "Before you push or take a pawn, ask what it opens.")]),
    "caro-kann-smothered-mate": dict(
        title="Caro-Kann Smothered Mate: how to avoid Nd6# after 5.Qe2",
        desc="How the Caro-Kann smothered mate works, step by step on the board: the quiet queen e2, the natural knight f6 and the checkmate on d6, plus the moves Black should play instead.",
        guide=[
            dict(h="The quiet move: queen e2", board=dict(moves="e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2", rings=["e2", "!e7"]), p=[
                "White's queen steps behind the knight on e4. Nothing is attacked yet, but the e-file now matters."]),
            dict(h="The fix: the other knight", board=dict(moves="e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2", arrows=["g:d7f6"]), p=[
                "Play knight d7 to f6 instead. You can also play queen c7 or knight b6. Each of them keeps your king safe."]),
            dict(h="The mistake: the natural knight to f6", board=dict(moves="e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2 Ngf6", rings=["!f6"], arrows=["r:e4d6"]), p=[
                "The knight from g8 attacks the knight on e4. It looks natural, but now the knight on e4 can jump to d6 with check."]),
            dict(h="Why it is mate", board=dict(moves="e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2 Ngf6 Nd6", rings=["!e8", "!d8", "!f8", "!d7", "!f7", "!e7"], arrows=["r:e2e7"]), p=[
                "Knight d6 gives check. The e-pawn can't take it, because the queen on e2 would then check your king along the open file. Every other square around the king is blocked by your own pieces."]),
        ],
        qa=[("How do I avoid the Caro-Kann smothered mate?", "After 1.e4 c6 2.d4 d5 3.Nc3 dxe4 4.Nxe4 Nd7 5.Qe2, don't play 5...Ngf6. Play 5...Ndf6, 5...Qc7 or 5...Nb6."),
            ("Why can't the e-pawn take the knight on d6?", "Because the queen on e2 pins it against the king along the e-file, once the knight has left e4."),
            ("Where does the name Caro-Kann come from?", "From Marcus Kann, who played 1...c6 in the 1880s, and Horatio Caro, who published analysis of it in 1886. Where exactly the joint name comes from isn't clear, according to chess historian Edward Winter."),
            ("What is the lesson?", "Before the natural move, ask what it takes away from your own king.")]),
    "tennison-icbm-trap": dict(
        title="ICBM Trap: how to keep your queen against the Tennison Gambit",
        desc="How the ICBM Trap in the Tennison Gambit works, step by step on the board, and the two ways Black stops it.",
        guide=[
            dict(h="Early way out: bishop to f5", board=dict(moves="Nf3 d5 e4 dxe4 Ng5", arrows=["g:c8f5"]), p=[
                "On move three, bring your bishop to f5. It protects the pawn on e4 and you are doing well."]),
            dict(h="Where the danger starts", board=dict(moves="Nf3 d5 e4 dxe4 Ng5 Nf6 d3 exd3 Bxd3", arrows=["r:d3h7"]), p=[
                "White's bishop and knight both point at your king side."]),
            dict(h="The fix: pawn to e6", board=dict(moves="Nf3 d5 e4 dxe4 Ng5 Nf6 d3 exd3 Bxd3", arrows=["g:e7e6"]), p=[
                "Play pawn to e6. It is calm, and you keep an extra pawn."]),
            dict(h="The mistake: pawn to h6", board=dict(moves="Nf3 d5 e4 dxe4 Ng5 Nf6 d3 exd3 Bxd3 h6", rings=["!g6"], arrows=["r:g5f7"]), p=[
                "The knight takes on f7. After your king takes back, the bishop checks on g6 and your queen is lost."]),
        ],
        qa=[("How do I stop the ICBM Trap?", "Play 3...Bf5, or later 5...e6 instead of 5...h6."),
            ("Why is it called ICBM?", "ICBM stands for Intercontinental Ballistic Missile. The nickname comes from a joke video on YouTube from 2020."),
            ("Who was Tennison?", "Otto Tennison (1834-1909), a Danish-American chess player. The gambit carries his name."),
            ("What is the lesson?", "A pawn move can leave a square behind it weak.")]),
    "owens-defence-trap": dict(
        title="Owen's Defence Trap: how to avoid the mate on g6",
        desc="How the Owen's Defence trap works, step by step on the board, and the calm move that avoids it.",
        guide=[
            dict(h="The moment to be careful", board=dict(moves="e4 b6 d4 Bb7 Bd3", arrows=["r:b7e4"]), p=[
                "Your bishop on b7 aims at the pawn on e4, and White protects it."]),
            dict(h="The fix: pawn to e6", board=dict(moves="e4 b6 d4 Bb7 Bd3", arrows=["g:e7e6"]), p=[
                "Play pawn to e6. It keeps your king covered."]),
            dict(h="The mistake: pawn to f5", board=dict(moves="e4 b6 d4 Bb7 Bd3 f5", rings=["!e8"]), p=[
                "The f-pawn leaves your king. White simply takes it, and after you grab on g2 the queen checks on h5."]),
            dict(h="The mate", board=dict(moves="e4 b6 d4 Bb7 Bd3 f5 exf5 Bxg2 Qh5+ g6 fxg6 Nf6 gxh7+ Nxh5 Bg6#", rings=["!e8"]), p=[
                "White gives up the queen, and the bishop mates on g6."]),
        ],
        qa=[("How do I avoid the Owen's Defence trap?", "After 1.e4 b6 2.d4 Bb7 3.Bd3, don't play 3...f5. Play 3...e6."),
            ("How old is this idea?", "About four hundred years: it appears with the Italian player Gioachino Greco."),
            ("What is the lesson?", "Before you grab material, look at the checks against your own king.")]),
}
for _t in TRAPS:
    if _t["slug"] in GUIDES: _t.update(GUIDES[_t["slug"]])
