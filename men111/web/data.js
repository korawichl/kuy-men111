const CHAPTERS = [
  {
    id: "ch04",
    folder: "04",
    shortTitle: "ชม.1 · Corrosion & Mfg",
    title: "Chapter 9: Corrosion & Manufacturing Processes",
    subtitle: "การกัดกร่อน 7 รูปแบบ, วิธีป้องกัน, กระบวนการผลิตโลหะ และอบชุบความร้อน",
    timeBudget: "60 นาที (ชม.ที่ 1)",
    totalPages: 31,
    slides: [
      {
        page: 1, pageEnd: 2,
        title: "ภาพรวมบทที่ 9 & เป้าหมายการเรียนรู้",
        points: [
          "เข้าใจกลไกไฟฟ้าเคมีของการกัดกร่อน และจำแนก 7 รูปแบบจากร่องรอยความเสียหาย",
          "เปรียบเทียบการขึ้นรูป (Forging, Rolling, Extrusion, Drawing, Casting) และการอบชุบ (Heat treatment)"
        ],
        hook: "จำแกนหลัก: Mechanism → Evidence → Process → Performance"
      },
      {
        page: 3,
        title: "ทำไมโลหะถึงผุกร่อน? (Free Energy)",
        hot: true,
        points: [
          "แร่ธาตุ (Mineral ore) มีพลังงานอิสระต่ำ = เสถียร",
          "เราใช้พลังงานถลุงให้เป็นโลหะบริสุทธิ์ (พลังงานสูง = ไม่เสถียร)",
          "เมื่อเจอ O₂ + ความชื้น โลหะจึงพยายามผุกร่อนกลับเป็นออกไซด์ที่เสถียรกว่า"
        ],
        hook: "โลหะบริสุทธิ์ = พลังงานสูง ไม่เสถียร → อยากกลับไปเป็นสนิม (พลังงานต่ำ)"
      },
      {
        page: 4,
        title: "Corrosion Cell ต้องมีครบ 4 องค์ประกอบ",
        hot: true, note: true,
        points: [
          "1. Anode: จ่าย e⁻ (เกิด Oxidation, โลหะละลาย)",
          "2. Cathode: รับ e⁻ (เกิด Reduction, ผุไม่ได้)",
          "3. Electrolyte: สารละลายนำไอออน",
          "4. Metallic Path: ทางเดินอิเล็กตรอน"
        ],
        hook: "ขาด 1 ใน 4 อย่าง การกัดกร่อนหยุดทันที! (หลักการป้องกันการกัดกร่อน)"
      },
      {
        page: 5,
        title: "Anode: ปฏิกิริยา Oxidation (สูญเสียเนื้อโลหะ)",
        note: true,
        points: [
          "M → Mⁿ⁺ + ne⁻ (โลหะเสียอิเล็กตรอน หลุดเป็นไอออนบวกลงอิเล็กโทรไลต์)",
          "การสูญเสียมวล/เนื้อโลหะ เกิดที่ Anode เท่านั้น"
        ]
      },
      {
        page: 6,
        title: "Cathode: ปฏิกิริยา Reduction (ไม่มีการสูญเสียโลหะ)",
        hot: true, note: true,
        points: [
          "สารละลายกรด (pH ต่ำ, เกิดง่าย): 2H⁺ + 2e⁻ → H₂ (เกิดฟองแก๊สไฮโดรเจน)",
          "สารละลายกลาง/เบส มี O₂ (เกิดยากกว่า): O₂ + 2H₂O + 4e⁻ → 4OH⁻"
        ],
        hook: "กรดเกิด H₂, น้ำกลาง/เบสใช้ออกซิเจนเกิด OH⁻"
      },
      {
        page: 7,
        title: "ตัวอย่าง: สังกะสี (Zn) ละลายในกรด HCl",
        points: [
          "Anode: Zn → Zn²⁺ + 2e⁻",
          "Cathode: 2H⁺ + 2e⁻ → H₂",
          "รวม: Zn + 2H⁺ → Zn²⁺ + H₂ (Cl⁻ ช่วยดุลประจุ ไม่เข้าสมการสุทธิ)"
        ]
      },
      {
        page: 8, pageEnd: 9,
        title: "SHE (0.000 V) & ตาราง Standard Potential (E°)",
        hot: true, note: true,
        points: [
          "SHE: 2H⁺ + 2e⁻ ⇌ H₂ กำหนด E° = 0.000 V (1 bar, 25°C)",
          "E° บวกมาก (เช่น Au, Pt, Cu) → ชอบรับ e⁻ (เป็น Cathode, ผุยาก)",
          "E° ลบมาก (เช่น Fe, Zn, Al, Mg) → ชอบจ่าย e⁻ (เป็น Anode, ผุง่าย)"
        ],
        hook: "บวกสูง = ผู้ดี (ไม่ผุ), ลบมาก = เสียสละ (ผุก่อน)"
      },
      {
        page: 10,
        title: "การคำนวณ E°cell (ตัวอย่าง Zn–Cu)",
        formula: true, note: true,
        points: [
          "Cu (+0.34 V) เป็น Cathode (รับ e⁻), Zn (-0.76 V) เป็น Anode (จ่าย e⁻)",
          "E°cell = E°cathode - E°anode = +0.34 - (-0.76) = +1.10 V",
          "ถ้า E°cell > 0 แปลว่าปฏิกิริยาเกิดขึ้นได้เอง (Spontaneous)"
        ],
        hook: "จำสูตร: E°cell = Cathode - Anode (ไม่ต้องกลับเครื่องหมายซ้ำสอง!)"
      },
      {
        page: 11,
        title: "ปัจจัย pH, ออกซิเจนละลาย และการไหล",
        points: [
          "น้ำที่กำจัด O₂ ออก (Deaerated) จะกัดกร่อนช้าลงมาก",
          "น้ำไหลเร็ว/กวนแรง → พา O₂ มาที่ผิวเร็วขึ้น → อัตราการกัดกร่อนสูงขึ้น"
        ]
      },
      {
        page: 12,
        title: "สนิมเหล็กจากหยดน้ำ (Microscopic Local Cell)",
        hot: true,
        points: [
          "ตรงกลางหยดน้ำ: ขาด O₂ → เป็น Anode (Fe ละลายเป็น Fe²⁺)",
          "ขอบหยดน้ำ: มี O₂ เยอะ → เป็น Cathode (เกิด OH⁻)",
          "Fe²⁺ + OH⁻ รวมตัวเป็นสนิมพรุนที่ไม่ปกป้องผิว"
        ],
        hook: "ตรงไหนอับ O₂ ตรงนั้นเป็น Anode (ผุเป็นหลุมตรงกลางหยดน้ำ)"
      },
      {
        page: 13,
        title: "7 รูปแบบการกัดกร่อน (ภาพรวม)",
        hot: true, note: true,
        points: [
          "1. Uniform 2. Galvanic 3. Crevice 4. Pitting 5. Intergranular (ใน Stainless steel) 6. Erosion-corrosion 7. Stress-corrosion cracking (SCC)"
        ]
      },
      {
        page: 14,
        title: "1. Uniform Attack (สม่ำเสมอ)",
        points: [
          "Anode/Cathode สลับตำแหน่งทั่วผิว → ความหนา t ลดลงสม่ำเสมอ",
          "ข้อดี: ตรวจสอบง่ายและคำนวณเผื่อความหนา (Corrosion allowance) ได้"
        ]
      },
      {
        page: 15,
        title: "2. Galvanic Corrosion (โลหะต่างชนิด)",
        hot: true,
        points: [
          "โลหะ 2 ชนิดต่อกันในอิเล็กโทรไลต์ ตัวที่ Active กว่า (E° ต่ำกว่า) จะเป็น Anode และผุเร็ว",
          "อันตรายที่สุด: Small Anode + Large Cathode (เช่น น็อตเหล็กยึดแผ่นทองเหลืองใหญ่)"
        ],
        hook: "Anode เล็ก + Cathode ใหญ่ = ละลายทะลุเร็วสุด!"
      },
      {
        page: 16,
        title: "3. Crevice Corrosion (ในช่องแคบ)",
        note: true,
        points: [
          "เกิดในซอกแคบ/ใต้ปะเก็น เพราะ O₂ เข้าไปเติมไม่ได้ → ข้างในเป็น Anode",
          "Cl⁻ วิ่งเข้าไป + ความเป็นกรด (H⁺) เพิ่มขึ้น → เร่งการละลายของโลหะ"
        ]
      },
      {
        page: 17,
        title: "4. Pitting Corrosion (หลุมลึก)",
        hot: true, note: true,
        points: [
          "มักเกิดกับ Stainless steel เมื่อฟิล์ม Passive แตกเฉพาะจุดในสารละลายที่มี Cl⁻",
          "มวลหายน้อยมาก แต่วิ่งเจาะทะลุลึกอย่างรวดเร็ว (Autocatalytic)"
        ]
      },
      {
        page: 18,
        title: "5. Stress-Corrosion Cracking (SCC)",
        hot: true, note: true,
        points: [
          "ต้องเกิดครบ 3 เงื่อนไขพร้อมกัน: 1) แรงดึง (Tensile stress) 2) สภาพแวดล้อมเฉพาะ 3) วัสดุที่ไว",
          "อันตรายมากเพราะสังเกตยาก: แตกแบบเปราะฉับพลันทั้งที่แรงต่ำกว่า Yield strength"
        ],
        hook: "วงกลม 3 วงซ้อนกัน: แรงดึง + สิ่งแวดล้อมเฉพาะ + วัสดุไว = แตกเปราะ"
      },
      {
        page: 19, pageEnd: 20,
        title: "การป้องกันและ Good Design",
        points: [
          "ตัดวงจรเซลล์: เลือกวัสดุ, เคลือบผิว, คุมสิ่งแวดล้อม, ออกแบบดี (Good Design)",
          "Good Design: เชื่อมต่อเนื่องแทนหมุดย้ำ (กัน Crevice), ใส่ปะเก็นฉนวนคั่นโลหะต่างชนิด, ท่อโค้งมน (กัน Erosion), ก้นถังเอียงระบายน้ำได้"
        ]
      },
      {
        page: 21,
        title: "Cathodic Protection (จ่าย e⁻ ให้โลหะ)",
        hot: true,
        points: [
          "Sacrificial Anode: ต่อกับโลหะที่ Active กว่า (เช่น Zn, Mg) ให้สละตัวผุแทน",
          "Impressed Current: ใช้แหล่งจ่ายไฟ DC ดัน e⁻ เข้าโครงสร้างจาก Anode เฉื่อย"
        ]
      },
      {
        page: 22, pageEnd: 23,
        title: "Manufacturing: 7 ตระกูลการผลิต",
        points: [
          "Casting (หล่อ), Forming (ขึ้นรูปพลาสติก), Machining (ตัดเฉือน), Joining (เชื่อม/ต่อ), Powder Metallurgy, Additive Mfg (3D Print), Thermal Processing (อบชุบ)"
        ]
      },
      {
        page: 24,
        title: "Casting (การหล่อโลหะ)",
        points: [
          "Melt → Pour (Pouring basin, Sprue, Runner) → Solidify → Shakeout",
          "Riser ทำหน้าที่เติมน้ำโลหะเข้าไปชดเชยการหดตัวขณะแข็งตัว"
        ]
      },
      {
        page: 25,
        title: "Bulk Forming (Rolling, Forging, Extrusion, Drawing)",
        note: true,
        points: [
          "Rolling (รีด), Forging (ทุบขึ้นรูป เกิด Strain hardening), Extrusion (อัดรีด เหมือนยาสีฟัน), Drawing (ดึงลวด)",
          "Hot working = แรงน้อย ดัดได้มาก | Cold working = ผิวสวย แข็งแรงขึ้น แต่ใช้แรงสูง"
        ]
      },
      {
        page: 26,
        title: "Machining (การตัดเฉือน)",
        note: true,
        points: [
          "กลึง (Turning): ชิ้นงานหมุน มีดอยู่กับที่",
          "กัด (Milling): ชิ้นงานอยู่กับที่ มีดหมุน",
          "ตัวแปรหลัก: Cutting speed (V), Feed (f), Depth of cut (d)"
        ]
      },
      {
        page: 27,
        title: "Welding (การเชื่อม): FZ vs HAZ",
        hot: true,
        points: [
          "Fusion Zone (FZ): บริเวณที่หลอมละลายและแข็งตัวใหม่เป็นโครงสร้างหล่อ",
          "Heat-Affected Zone (HAZ): ไม่หลอม แต่ได้รับความร้อนจนเกรนโต/เปลี่ยนเฟส",
          "การหดตัวหลังเย็นอาจทำให้เกิดความเค้นดึงตกค้างและการบิดตัว"
        ]
      },
      {
        page: 28,
        title: "Additive Manufacturing (3D Print โลหะ)",
        points: [
          "CAD → Slice เป็นชั้น → Laser หลอมผงทีละชั้น → เอา Support ออก → Post-process",
          "ทำรูปทรงซับซ้อนได้ แต่ต้องระวังรูพรุน, Anisotropy และความเค้นตกค้าง"
        ]
      },
      {
        page: 29,
        title: "Annealing (การอบอ่อน)",
        points: [
          "3 ขั้น: Heat → Hold/Soak → Controlled Cool",
          "ทำให้เกิด Recovery & Recrystallization (เกรนใหม่สมมาตร ลด Dislocation) → ลดความเค้น เพิ่มความเหนียวและความนิ่ม"
        ]
      },
      {
        page: 30, pageEnd: 31,
        title: "TTT / CCT Diagram (การเย็นตัวของ Austenite)",
        hot: true,
        points: [
          "เย็นช้า → Ferrite + Pearlite (นิ่ม เหนียว)",
          "เย็นปานกลาง → Fine Pearlite / Bainite",
          "เย็นเร็วมาก (เร็วกว่า Critical cooling rate) → Martensite (แข็งมาก แต่เปราะ)"
        ],
        hook: "ช้า = Pearlite, กลาง = Bainite, เร็วจัด = Martensite"
      }
    ]
  },
  {
    id: "ch06",
    folder: "06",
    shortTitle: "ชม.2 · Composite",
    title: "Composite Materials (วัสดุคอมพอสิท)",
    subtitle: "กฎการผสม Isostrain/Isostress, เส้นใย, PMC/MMC/CMC, คอนกรีต และไม้",
    timeBudget: "60 นาที (ชม.ที่ 2)",
    totalPages: 40,
    slides: [
      {
        page: 1, pageEnd: 2,
        title: "นิยาม & การแบ่งกลุ่มคอมพอสิท",
        hot: true,
        points: [
          "Composite = Matrix phase (เนื้อพื้น ต่อเนื่องล้อมรอบ) + Dispersed phase (ตัวเสริมแรง)",
          "แบ่ง 3 กลุ่ม: Particle-reinforced, Fiber-reinforced (ยาว/สั้น, เรียง/สุ่ม), Structural (Laminate/Sandwich)"
        ]
      },
      {
        page: 3, pageEnd: 5,
        title: "Particle-Reinforced Composites",
        points: [
          "ตัวอย่าง: คอนกรีต (ซีเมนต์ + ทราย/หิน), เครื่องมือตัด (Ni + WC), ผ้าเบรก (ฟีนอลิก + ผงเซรามิก)",
          "ผงเล็กละเอียดกระจายสม่ำเสมอ → เพิ่มความแข็งแรงและแข็ง (เช่น Ni + ทอเรีย, Al + Al₂O₃)",
          "Modulus ประเมินจาก Rule of mixtures ตามสัดส่วนปริมาตร Vp"
        ]
      },
      {
        page: 6,
        title: "การจัดเรียงเส้นใย: Anisotropic vs Isotropic",
        hot: true,
        points: [
          "เรียงขนานแนวเดียวกัน → Anisotropic (สมบัติขึ้นกับทิศทาง แข็งแรงสุดตามแนวยาว)",
          "เรียงแบบสุ่ม/อิสระ → Isotropic (แข็งแรงเท่ากันทุกทิศทาง)"
        ]
      },
      {
        page: 7, pageEnd: 9,
        title: "แนวยาวขนานเส้นใย: Isostrain & ตัวอย่างคำนวณ",
        hot: true, formula: true,
        points: [
          "ดึงตามแนวยาว: เนื้อพื้นและเส้นใยยืดเท่ากัน (Isostrain: εc = εm = εf)",
          "สูตร: Ec = Em·Vm + Ef·Vf",
          "ตัวอย่าง (Slide 9): ใยแก้ว 40% (69 GPa) + เรซิน 60% (3.4 GPa) → Ec = 3.4(0.6) + 69(0.4) = 29.64 GPa"
        ],
        hook: "ขนานเส้นใย = Isostrain = คูณบวกกันตรงๆ (EmVm + EfVf)"
      },
      {
        page: 10,
        title: "แนวขวางตั้งฉากเส้นใย: Isostress",
        hot: true, formula: true,
        points: [
          "แรงตั้งฉาก 90° กับเส้นใย: ความเค้นเท่ากัน (Isostress: σc = σm = σf)",
          "สูตร: 1/Ec = Vm/Em + Vf/Ef  หรือ  Ec = (Em·Ef) / (Em·Vf + Ef·Vm)"
        ],
        hook: "ตั้งฉากเส้นใย = Isostress = บวกแบบส่วนกลับ (เหมือนตัวต้านทานขนาน)"
      },
      {
        page: 11, pageEnd: 12,
        title: "เฟสเส้นใย 3 กลุ่ม (Whiskers, Fibers, Wires)",
        points: [
          "Whiskers: ผลึกเดี่ยวไร้ตำหนิ แข็งแรงสุด แต่แพงมาก (SiC, Al₂O₃, แกรไฟต์)",
          "Fibers: หลายผลึก/อสัณฐาน ขนาดเล็ก (แก้ว, คาร์บอน, อะรามิด, โบรอน)",
          "Wires: เส้นลวดขนาดใหญ่กว่า (เหล็กกล้าเสริมยางรถ, Mo, W)"
        ]
      },
      {
        page: 13,
        title: "หน้าที่ของเนื้อพื้น (Matrix)",
        hot: true,
        points: [
          "แบ่งเป็น MMC (โลหะ), PMC (พอลิเมอร์), CMC (เซรามิก)",
          "หน้าที่ 2 ข้อ: 1) ประสานและถ่ายโอนแรงไปยังเส้นใย 2) ป้องกันผิวเส้นใยไม่ให้เสียหาย"
        ]
      },
      {
        page: 14, pageEnd: 15,
        title: "PMC: วัสดุเนื้อพื้นพอลิเมอร์",
        points: [
          "Thermoset: Polyester ไม่อิ่มตัว, Vinyl ester (ถูก) | Epoxy (แพงกว่า ใช้เชิงพาณิชย์/อากาศยาน)",
          "Thermoplastic ทนร้อน: Polyimide (~230°C), PEEK, PPS, PEI (ด้านอากาศยาน)"
        ]
      },
      {
        page: 16, pageEnd: 20,
        title: "เส้นใยเสริมแรงใน PMC (แก้ว, คาร์บอน, อะรามิด)",
        hot: true,
        points: [
          "ใยแก้ว: หาง่าย ขึ้นรูปง่าย แรงดึงจำเพาะสูง เฉื่อยเคมี → ตัวถังรถ เรือ ท่อ",
          "ใยคาร์บอน: รักษา Modulus ที่อุณหภูมิสูง ทนชื้น/เคมี (เคลือบอีพอกซีก่อนผลิต) → กีฬา เครื่องบิน จรวด",
          "อะรามิด (Kevlar/Nomex): แข็งแรงจำเพาะเหนือโลหะ เหนียวดัดโค้งได้ → เสื้อกันกระสุน; ข้อเสีย: แพ้กรดแก่-ด่างแก่"
        ]
      },
      {
        page: 21, pageEnd: 22,
        title: "การผลิต PMC: Hand Lay-up, Spray-up, Pultrusion",
        points: [
          "Hand Lay-up / Spray-up: วางผืนใยหรือพ่นเส้นใย+เรซิน แล้วใช้ลูกกลิ้งรีดไล่อากาศ",
          "Pultrusion: ดึงเส้นใยชุบเรซินผ่านดาย → หน้าตัดคงที่ ยาวต่อเนื่อง กำลังผลิตสูง (แท่ง ท่อ)"
        ]
      },
      {
        page: 23, pageEnd: 24,
        title: "การผลิต PMC: Filament Winding",
        points: [
          "พันเส้นใยชุบเรซิน (หรือ Prepreg) รอบไส้แกนอย่างแม่นยำ → บ่ม → ถอดแกน",
          "ได้ชิ้นส่วนกลวงแข็งแรงจำเพาะสูงมาก (ถังความดันสูง ท่อ โครงมอเตอร์จรวด)"
        ]
      },
      {
        page: 25, pageEnd: 27,
        title: "Structural Composites: Laminate & Sandwich Panels",
        hot: true,
        points: [
          "Laminate: เรียงแผ่นเสริมแรงสลับชั้น",
          "Sandwich Panels: แผ่นหน้า (Face sheet) แข็งแรงรับแรงดัด/ในระนาบ + ชั้นแกนกลาง (Core: โฟม ไม้บัลซา รังผึ้ง) เบา ต้านแรงตั้งฉากและแรงเฉือน"
        ]
      },
      {
        page: 28,
        title: "ยางมะตอยผสม (Asphalt Concrete)",
        points: [
          "ยางมะตอย (คล้ายเทอร์โมพลาสติก) + หินย่อย (ต้องมีเหลี่ยมมุมมากเพื่อให้ยึดเกาะดี ไม่ลื่น)",
          "ถ้ายางมะตอยมากเกิน อากาศร้อนจะเยิ้มขึ้นผิวทำให้ถนนลื่น"
        ]
      },
      {
        page: 29, pageEnd: 30,
        title: "ไม้ (Wood) — คอมพอสิทธรรมชาติ",
        hot: true,
        points: [
          "เนื้อพื้น = Lignin + เส้นใย = Cellulose (พันธะไฮโดรเจนแข็งแรง) + Hemicellulose",
          "แข็งแรงตามแนวยาว (พันธะโควาเลนต์) > แนวขวาง",
          "เมื่อไล่ความชื้น: หดตัวแนวขวางมากกว่าแนวยาว → ทำให้ไม้บิดตัว"
        ]
      },
      {
        page: 31, pageEnd: 32,
        title: "MMC (Metal-Matrix Composites)",
        points: [
          "โลหะเหนียว (Al, Mg, Cu, Superalloy) + ผง/เส้นใยเซรามิก → เพิ่มแข็งแรง เบา ทนสึก",
          "Cermet (โลหะ + ผงเซรามิก) จัดอยู่ในกลุ่ม MMC",
          "ผลิต 2 ขั้น: ทำให้เนื้อแน่น → ขึ้นรูปโลหะทั่วไป (เพลาขับ ชิ้นส่วนอวกาศ)"
        ]
      },
      {
        page: 33, pageEnd: 34,
        title: "CMC (Ceramic-Matrix Composites)",
        hot: true,
        points: [
          "วัตถุประสงค์หลัก: เพิ่มความเหนียว (ขวางการขยายตัวของรอยแตกในเซรามิกที่เปราะ)",
          "ตัวอย่าง: Al₂O₃ เสริมวิสเกอร์ SiC ทำใบตัดโลหะ (ทนกว่า Cermet) ผลิตด้วย Hot pressing / HIP"
        ]
      },
      {
        page: 35, pageEnd: 38,
        title: "คอนกรีต & คอนกรีตเสริมเหล็ก",
        points: [
          "จัดเป็น CMC (ปูนซีเมนต์พอร์ตแลนด์ + หิน + กรวด + ทราย + น้ำ) แข็งตัวด้วยปฏิกิริยา Hydration",
          "น้ำน้อยเกิน → ยึดเกาะไม่สมบูรณ์ มีรูพรุน แข็งแรงต่ำ",
          "รับแรงดึงน้อยกว่าแรงอัด 10–15 เท่า → ต้องเสริมเหล็ก (ขยายตัวความร้อนใกล้กัน ทำผิวขรุขระเพื่อ Interlocking)"
        ]
      },
      {
        page: 39, pageEnd: 40,
        title: "คอนกรีตอัดแรง: Pre-tension vs Post-tension",
        hot: true,
        points: [
          "Pre-tension: ดึงลวด (Tendons) ให้ยืด ก่อน เทคอนกรีต → แข็งตัวแล้วปล่อยลวดให้หดดึงคอนกรีต",
          "Post-tension: ร้อยลวดในท่อ (Conduit) → เทคอนกรีตให้แข็ง ก่อน → ดึงลวดด้วยแม่แรงแล้วล็อค → อัดปูนเติมช่องว่าง (สะพานรถไฟ)"
        ],
        hook: "Pre = ดึงก่อนเท | Post = เทก่อนดึง"
      }
    ]
  },
  {
    id: "ch07",
    folder: "07",
    shortTitle: "ชม.3 · Polymer",
    title: "Polymeric Materials (วัสดุพอลิเมอร์)",
    subtitle: "ปฏิกิริยา, โครงสร้างโซ่, Tg/Tm, เทอร์โมพลาสติก/เทอร์โมเซต/ยาง และการขึ้นรูป",
    timeBudget: "75 นาที (ชม.ที่ 3)",
    totalPages: 69,
    slides: [
      {
        page: 1, pageEnd: 7,
        title: "ภาพรวม & นิยามพอลิเมอร์",
        points: [
          "ข้อดี: เบา ทนเคมี ไม่เป็นสนิม ฉนวนไฟ/ร้อน ราคาถูก",
          "ธรรมชาติ (ใยไหม, ยางธรรมชาติ, เซลลูโลส) vs สังเคราะห์ (PE, ไนลอน, เบคาไลท์)",
          "มอนอเมอร์ต่อกันเป็นลูกโซ่ด้วยพันธะโควาเลนต์"
        ]
      },
      {
        page: 8, pageEnd: 10,
        title: "Addition Polymerization (3 ขั้นตอน)",
        points: [
          "1. Initiation: ตัวเร่ง (ROOR) สร้างอนุมูลอิสระ",
          "2. Propagation: มอนอเมอร์ต่อสายโซ่ยาวขึ้นเรื่อยๆ",
          "3. Termination: ปลายสายมาเชื่อมรวมกันเพื่อจบปฏิกิริยา (ไม่มีผลพลอยได้)"
        ]
      },
      {
        page: 11,
        title: "Homopolymer (หน่วยซ้ำที่ต้องรู้จัก)",
        points: [
          "PE (เอทิลีน: H ล้วน), PP (มี CH₃), PVC (มี Cl), PS (มีวงเบนซีน)"
        ]
      },
      {
        page: 12,
        title: "Stereoisomers ของ PP (Isotactic / Syndiotactic / Atactic)",
        hot: true,
        points: [
          "คุมได้ในขั้น Propagation:",
          "Isotactic (CH₃ อยู่ฝั่งเดียวกันหมด): ผลึกสูง จุดหลอมเหลวสูง แข็งแรงทนร้อนที่สุด",
          "Syndiotactic (สลับซ้ายขวา) | Atactic (เรียงมั่ว: อสัณฐาน นิ่ม)"
        ],
        hook: "Iso = ฝั่งเดียวกัน = ผลึกสูง ทนร้อนสุด!"
      },
      {
        page: 13,
        title: "Copolymer (มอนอเมอร์ต่างชนิด 4 แบบ)",
        points: [
          "Random (ABAABB), Alternating (ABABAB), Block (AAABBB), Graft (กิ่งเกาะสายหลัก)",
          "เช่น PS (แข็งเปราะ) ทำโคพอลิเมอร์กับยางบิวทาไดอีน → เหนียวขึ้น"
        ]
      },
      {
        page: 14, pageEnd: 15,
        title: "Condensation Polymerization (แบบควบแน่น)",
        points: [
          "2 มอนอเมอร์จับกันแล้วปล่อยโมเลกุลเล็ก (H₂O, CO₂) เช่น ไนลอน, พอลิเอสเทอร์",
          "ถ้าใช้ Trifunctional monomer จะได้โครงสร้างแบบตาข่าย (เช่น ฟีนอลฟอร์มัลดีไฮด์)"
        ]
      },
      {
        page: 16, pageEnd: 20,
        title: "สารเติมแต่ง (Polymer Additives)",
        hot: true,
        points: [
          "Fillers: เพิ่มแรงดึง/อัด/ขัดสี (ซิลิกา เขม่าดำ CaCO₃) แต่ทำให้เปราะขึ้น",
          "Plasticizers: แทรกระหว่างโซ่ ทำให้นิ่มเหนียวขึ้น ลดความแข็ง (เช่น DOP ใน PVC)",
          "Stabilizers: Heat (PVC), UV (PE/PP), Antioxidant (ยางธรรมชาติ)",
          "Flame retardants: ต้านไฟ (PVC/Teflon ต้านไฟดีอยู่แล้วเพราะมี Cl, F)"
        ]
      },
      {
        page: 21, pageEnd: 22,
        title: "โครงสร้างโมเลกุล 4 แบบ",
        points: [
          "Linear (เส้นตรง: van der Waals/H-bond), Branched (มีกิ่ง: ความหนาแน่นต่ำลง)",
          "Crosslinked (เชื่อมหลวมๆ เช่น วัลคาไนซ์ยางด้วย S), Network (ตาข่าย 3 มิติ: อีพอกซี เบคาไลท์)"
        ]
      },
      {
        page: 23, pageEnd: 27,
        title: "พฤติกรรมทางความร้อน: Tg และ Tm",
        hot: true,
        points: [
          "ต่ำกว่า Tg: Glassy state (แข็ง เปราะ โมเลกุลไม่ขยับ)",
          "ผ่าน Tg: ส่วน Amorphous ขยับได้ → Rubbery state (นิ่มคล้ายยาง)",
          "ผ่าน Tm: ส่วน Crystalline หลอม → Molten state (ของเหลว)",
          "Semi-crystalline มีทั้ง Tg และ Tm (สำคัญต่อการเลือกอุณหภูมิใช้งานและขึ้นรูป)"
        ],
        hook: "Tg = อสัณฐานเริ่มขยับ (แข็ง→ยาง) | Tm = ผลึกหลอม (ยาง→เหลว)"
      },
      {
        page: 28, pageEnd: 32,
        title: "Thermoplastic กลุ่มทั่วไป (PE, PP, PVC, PS)",
        points: [
          "หลอมซ้ำ/รีไซเคิลได้ (เปลี่ยนทางกายภาพอย่างเดียว)",
          "PE: ถูก เหนียว ทนกัดกร่อน | PP: ทนร้อน/เคมี ไม่ดูดชื้น",
          "PVC: ทนเคมี หน่วงไฟ แต่ไม่เสถียรความร้อนตอนขึ้นรูป (ต้องใส่ Heat stabilizer + Plasticizer)",
          "PS: ใส เปราะ (GPPS) → HIPS (ผสมยางให้เหนียว), EPS (โฟม)"
        ]
      },
      {
        page: 33, pageEnd: 37,
        title: "Thermoplastic กลุ่มวิศวกรรม (PMMA, PC, PTFE, Nylon, PEEK, PET/PBT)",
        points: [
          "PMMA (อะคริลิก): ใส แข็ง ทนกระแทกกว่ากระจก | PC: ใส ทนกระแทกดีเยี่ยม แม่นยำสูง",
          "PTFE (เทฟลอน): ทนร้อน/เคมี เสียดทานต่ำมาก (แต่ทนสึกต่ำ) | Nylon: ทนกระแทก/สึก แต่ดูดน้ำสูง",
          "Acetal: ทนล้า ขนาดเสถียร แต่ติดไฟง่าย | PEEK: ทนร้อนสูงมาก (~240°C) ไฟไหม้ยาก",
          "PBT ทนอุณหภูมิสูงดีกว่า PET (บางครั้งใช้แทนเทอร์โมเซตได้)"
        ]
      },
      {
        page: 38, pageEnd: 42,
        title: "Thermosetting (หลอมซ้ำไม่ได้)",
        hot: true,
        points: [
          "เปลี่ยนทั้งกายภาพ+เคมี เกิด Crosslink หนาแน่น (Network) → โดนร้อนซ้ำจะไหม้/สลาย",
          "Epoxy (กาว ฉนวน), Phenolic/Bakelite (ฉนวนไฟ/ร้อน), Melamine (แข็ง ทนร้อน/ขีดข่วน), Unsaturated Polyester (ทำคอมพอสิท)"
        ]
      },
      {
        page: 43, pageEnd: 46,
        title: "Elastomer & Vulcanization",
        hot: true,
        points: [
          "Crosslink หลวมๆ ทำให้ยืดได้มากและคืนรูปเร็วเมื่อปล่อยแรง",
          "Vulcanization: เติมกำมะถัน (S₈) + ความร้อน เพื่อสร้าง Crosslink ระหว่างสายโซ่ยาง"
        ]
      },
      {
        page: 47, pageEnd: 49,
        title: "ชนิดของยาง (NR, SBR, NBR, CR, Silicone)",
        hot: true,
        points: [
          "NR (ยางธรรมชาติ): ดึง/ฉีก/ล้าดี แต่ไม่ทนน้ำมันไม่มีขั้ว ความร้อน O₂",
          "SBR: ทนสึกดี แรงดึงต่ำ ไม่ทนน้ำมัน",
          "NBR: ทนน้ำมันปิโตรเลียม/ไฮโดรคาร์บอนไม่มีขั้วดีมาก!",
          "CR: ทนอากาศและน้ำมันเชื้อเพลิง | Silicone: ทนร้อน/O₃/แดด ไม่มีพิษ (การแพทย์/อาหาร) แต่ทนดึง/ขัดถูต่ำ แพง"
        ]
      },
      {
        page: 50, pageEnd: 52,
        title: "ปัจจัยการเปลี่ยนรูป (อุณหภูมิ, Plasticizer, Filler)",
        points: [
          "T < Tg → เปราะ | T สูงขึ้น → อ่อนตัว ยืดได้มากขึ้น",
          "Plasticizer ทำให้อ่อนตัวลง | Filler ทำให้แข็งแกร่งขึ้นแต่เข้าใกล้พฤติกรรมเปราะ"
        ]
      },
      {
        page: 53, pageEnd: 55,
        title: "การเสื่อมสภาพ (พองบวม & Scission)",
        hot: true, note: true,
        points: [
          "พองบวม/ละลาย: ของเหลวโครงสร้างคล้ายกันแทรกเข้าโซ่",
          "Scission (สายโซ่ขาด): จากความร้อน (เสถียรภาพตามพันธะ C-F > C-H > C-Cl), จาก O₂/O₃ (กัดพันธะคู่ยางธรรมชาติ), จากรังสี (UV/X-ray/Gamma)"
        ],
        hook: "จำลำดับทนร้อน: C-F > C-H > C-Cl (เทฟลอนทนสุด PVC ทนน้อย)"
      },
      {
        page: 56, pageEnd: 59,
        title: "พอลิเมอร์สมัยใหม่ (UHMWPE, LCP, TPE, PLA)",
        note: true,
        points: [
          "UHMWPE: น้ำหนักโมเลกุลสูงกว่า HDPE 10 เท่า ลื่นมาก แกร่ง (เสื้อเกราะ เอ็นตกปลา)",
          "LCP (ผลึกเหลว): แท่งยาวเรียงระเบียบ ไหลดีมาก ขึ้นรูปซับซ้อน",
          "TPE: นิ่มเหมือนยาง แต่หลอมรีไซเคิลได้เหมือนเทอร์โมพลาสติก (SBS, PP/EPDM)",
          "Bioplastic (PLA): ทำจากแป้ง ย่อยสลายได้ ใช้พิมพ์ 3 มิติ"
        ]
      },
      {
        page: 60, pageEnd: 64,
        title: "การขึ้นรูป Thermoplastic (Injection, Extrusion, Blow, Thermoforming, Calendering)",
        hot: true,
        points: [
          "Injection: ฉีดเข้าแบบ งานซับซ้อน ผลิตจำนวนมาก",
          "Extrusion: อัดผ่านดาย → หน้าตัดคงที่ ยาวต่อเนื่อง (ท่อ แท่ง ฟิล์ม)",
          "Blow molding: เป่า → ภาชนะกลวง ปากแคบ (ขวด)",
          "Thermoforming: อุ่นแผ่นแล้วดูดสุญญากาศติดแม่พิมพ์ | Calendering: รีดผ่านลูกกลิ้ง (แผ่น/ฟิล์ม PVC)"
        ]
      },
      {
        page: 65, pageEnd: 69,
        title: "การขึ้นรูป Thermoset/ยาง & 3D Print",
        points: [
          "Compression: อัดในแม่พิมพ์ (ส่วนเกินล้น = Flash) | Transfer: มีห้อง Pot ดันผ่านสปรู (ส่วนเกิน = Flash pad) เหมาะงานมีอินเสิร์ต",
          "Casting: เทของเหลวหนืดต่ำ (ซิลิโคน อีพอกซี) จำนวนน้อย | 3D Printing (FDM): ต้นแบบรวดเร็ว"
        ]
      }
    ]
  },
  {
    id: "ch01",
    folder: "01",
    shortTitle: "ชม.4 · Ceramics Pt.1",
    title: "Engineering Ceramics Part 1",
    subtitle: "พันธะ โครงสร้างผลึกไอออนิก เปรียบเทียบ 3 วัสดุ วัตถุทนไฟ และกลุ่มเซรามิก",
    timeBudget: "55 นาที (ชม.ที่ 4)",
    totalPages: 57,
    slides: [
      {
        page: 1, pageEnd: 9,
        title: "บทนำ & ตัวแปรกำหนดสมบัติ",
        points: [
          "องค์ประกอบเคมี + โครงสร้างผลึก + การผลิต → โครงสร้างจุลภาค → สมบัติ → เลือกใช้งาน"
        ]
      },
      {
        page: 10, pageEnd: 11,
        title: "องค์ประกอบเคมี & พันธะ",
        points: [
          "Oxide (โลหะ + O: Al₂O₃, SiO₂, MgO) vs Non-oxide (โลหะ + C, N, B, Si: SiC, Si₃N₄)",
          "พันธะ Ionic / Covalent แข็งแรงมาก ไม่มีอิเล็กตรอนอิสระ"
        ]
      },
      {
        page: 12, pageEnd: 18,
        title: "โครงสร้างผลึกไอออนิก (AX, AX₂, ABX₃, AB₂X₄)",
        points: [
          "จัดเรียงขึ้นกับขนาดและประจุของไอออน ต้องแน่นและสมดุลประจุ (อัตราส่วนไม่จำเป็นต้องเป็น 1:1 เสมอ)",
          "Anions (ใหญ่) เรียงเป็นโครงหลัก, Cations (เล็ก) แทรกในช่องว่าง (Interstitial)",
          "ชนิด: AX (Rock salt, CsCl, Zinc Blende), AX₂ (Fluorite), ABX₃ (Perovskite), AB₂X₄ (Spinel)"
        ]
      },
      {
        page: 19, pageEnd: 22,
        title: "Silicate Ceramics & Carbon",
        points: [
          "Silicate: หน่วยย่อยคือทรงสี่หน้า SiO₄⁴⁻ เชื่อมต่อกันได้หลายแบบ (เช่น แบบชั้นในดินเหนียว)",
          "Carbon (อนินทรีย์อโลหะ): Graphite (แบบชั้น), Diamond (ผลึกแข็งสุด), Fullerene, CNT"
        ]
      },
      {
        page: 23, pageEnd: 29,
        title: "สมบัติจากพันธะ & การจัดเรียงอะตอม",
        points: [
          "พันธะแข็งแรง → จุดหลอมเหลวสูงมาก (HfC 4150°C, SiC 2500°C, Al₂O₃ 2050°C) แข็งตึง แต่เปราะ",
          "ไม่มี e⁻ อิสระ → ฉนวนไฟฟ้า โปร่งใส เฉื่อยเคมี",
          "Close-packed (แน่น) → แข็ง/Modulus สูง | Amorphous (หลวม) → สมบัติลดลง"
        ]
      },
      {
        page: 30, pageEnd: 32,
        title: "เปรียบเทียบ Polymer vs Metal vs Ceramic",
        hot: true,
        points: [
          "ความหนาแน่น/น้ำหนัก: Polymer < Ceramic < Metal",
          "จุดหลอมเหลว / ความแข็ง / Rigidity: Polymer < Metal < Ceramic",
          "ความเหนียว (Ductility): Ceramic < Metal < Polymer",
          "ฉนวนไฟฟ้า / ทนกัดกร่อน: Metal < Ceramic / Polymer"
        ],
        hook: "เซรามิกชนะเลิศเรื่อง แข็ง-ทนร้อน-ฉนวน แต่แพ้เรื่อง เปราะ (Ductility ต่ำสุด)"
      },
      {
        page: 33, pageEnd: 36,
        title: "วัตถุทนไฟ (Refractories) & ผลของรูพรุน",
        hot: true,
        points: [
          "ต้องทนร้อนสูง ไม่หลอม ไม่เปลี่ยนเคมี เป็นฉนวน (อิฐเตาหลอม, Kiln furniture)",
          "ต้องคุมรูพรุนให้น้อย → แข็งแรง รับน้ำหนัก ทนกัดกร่อนดีขึ้น",
          "ทริค: เลือกวัตถุทนไฟที่มีองค์ประกอบเคมีคล้ายกับวัสดุที่จะสัมผัสที่อุณหภูมิสูง"
        ]
      },
      {
        page: 37, pageEnd: 41,
        title: "วัตถุทนไฟ 4 ชนิด (Fireclay, Silica, Basic, Special)",
        points: [
          "Fireclay: อะลูมินา-ซิลิกา (25–45%) ฉนวน/ไม่รับน้ำหนักมาก",
          "Silica (Acid): ทนตะกรันกรด รับน้ำหนักที่อุณหภูมิสูง (1650°C หลังคาเตา)",
          "Basic: แมกนีเซีย (MgO) ทนตะกรันเบส ใช้ผลิตเหล็ก",
          "Special: บริสุทธิ์สูง พรุนน้อย (Al₂O₃, ZrO₂, SiC, Graphite — ระวัง Graphite เกิน 800°C เกิดออกซิเดชัน)"
        ]
      },
      {
        page: 42, pageEnd: 43,
        title: "การกัดกร่อนของเซรามิก & การประยุกต์",
        points: [
          "เฉื่อยเคมี ทนอากาศ แต่บางชนิดเกิด Hydration กับน้ำได้ (ต้องคุมความชื้น/เคลือบผิว)",
          "ประยุกต์: ใบพัดเครื่องยนต์ เกราะทหาร แพ็คเกจอิเล็กทรอนิกส์ เครื่องมือตัด อวัยวะเทียม"
        ]
      },
      {
        page: 44, pageEnd: 46,
        title: "การจำแนกกลุ่ม & Clay-Based Ceramics",
        points: [
          "Clay-based ประกอบด้วย 3 อย่างหลัก: ดินเหนียว (Clay) + ซิลิกา (Silica) + เฟลด์สปาร์ (Feldspar) → อิฐ กระเบื้อง"
        ]
      },
      {
        page: 47, pageEnd: 48,
        title: "Glass vs Glass-Ceramic",
        hot: true,
        points: [
          "Glass: อสัณฐาน (ไม่ตกผลึก) ใส เรียบ ทนเคมี (ยกเว้น HF) แต่เปราะและแพ้ Thermal Shock",
          "Glass-Ceramic: กระตุ้นให้ตกผลึก → แข็งแรง ทนเคมี ทน Thermal Shock ดี ใช้งานความร้อนสูงได้"
        ]
      },
      {
        page: 49, pageEnd: 57,
        title: "Cementing, Advanced Ceramics & คำถาม Wrap Up",
        hot: true,
        points: [
          "Plaster of Paris (2CaSO₄·H₂O): ใช้ทำแม่พิมพ์หล่อเซรามิกเพราะพรุนละเอียด",
          "Wrap Up: แก้ว, ปูนซีเมนต์, กลาสเซรามิก จัดเป็นเซรามิกทั้งหมด | Thermal Shock = แตกจากอุณหภูมิเปลี่ยนฉับพลัน"
        ]
      }
    ]
  },
  {
    id: "ch02",
    folder: "02",
    shortTitle: "ชม.5 · Ceramics Pt.2",
    title: "Engineering Ceramics Part 2 (Processing)",
    subtitle: "Sintering 2 แบบ, การขึ้นรูป, การผลิตแก้ว/กลาสเซรามิก และปูนซีเมนต์ปอร์ตแลนด์",
    timeBudget: "55 นาที (ชม.ที่ 5)",
    totalPages: 65,
    slides: [
      {
        page: 1, pageEnd: 7,
        title: "บทนำ Ceramic Processing",
        points: [
          "คำว่า Ceramic มาจากภาษากรีก keramikos = ของที่ถูกเผา (Firing)",
          "กระบวนการผลิตเป็นตัวกำหนดโครงสร้างจุลภาคและสมบัติสุดท้าย"
        ]
      },
      {
        page: 8, pageEnd: 11,
        title: "Solid-State Sintering (เผาผนึกสถานะของแข็ง)",
        hot: true,
        points: [
          "Green body (ก่อนเผา) มีรูพรุนมาก ไม่แข็งแรง",
          "เมื่อเผา อะตอมแพร่ (Diffusion) มาเชื่อมกัน → เกิด Densification (รูพรุนลดลง ความหนาแน่นและแข็งแรงเพิ่ม เกรนโตขึ้น)",
          "Solid-state ใช้กับวัสดุเฟสเดียว ไม่มีของเหลวเกิดขึ้น"
        ]
      },
      {
        page: 12, pageEnd: 13,
        title: "Solid-State vs Liquid-Phase Sintering",
        hot: true,
        points: [
          "Solid-state: บริสุทธิ์สูง, อุณหภูมิเผาสูง, ไม่มีเฟสแก้ว, ทนอุณหภูมิใช้งานสูงได้ดีกว่า",
          "Liquid-phase: เฟสผสม, เกิดของเหลวไหลเข้ารูพรุน, อุณหภูมิเผาต่ำกว่า, มีเฟสแก้วเหลืออยู่ → ทนความร้อนใช้งานได้ต่ำกว่า (เฟสแก้วอ่อนตัว)"
        ],
        hook: "Liquid เผาต่ำกว่าแต่ทนร้อนใช้งานแพ้ Solid เพราะมีเฟสแก้ว"
      },
      {
        page: 14, pageEnd: 15,
        title: "ผลของรูพรุน (Porosity)",
        points: [
          "รูพรุนมาก → Modulus และ Flexural strength ลดลง",
          "น้ำซึมเข้าทำปฏิกิริยา Hydration ทำให้แตกร้าวเร็ว → ป้องกันโดย Coating / Glazing (เคลือบผิว)"
        ]
      },
      {
        page: 16, pageEnd: 22,
        title: "การขึ้นรูป, การอบแห้ง และการหดตัว",
        points: [
          "ขึ้นรูปก่อนเผา (Slip casting, ปาดผิว, Extrusion) Green body ต้องแข็งแรงพอสำหรับการตกแต่งก่อนเผา",
          "อบแห้ง (Drying) → หดตัว (Drying shrinkage) | เผา (Firing) → Densification หดตัวอีก ~20%"
        ]
      },
      {
        page: 23, pageEnd: 27,
        title: "Advanced Ceramics: Hot Pressing & HIP",
        points: [
          "Pressure-Assisted Sintering (Hot Pressing / HIP): อัดแรงดันพร้อมเผา",
          "ได้ Net shape, คุมเกรนละเอียด, หนาแน่นสูงมาก, เผาผงจุดหลอมสูงได้; ข้อเสีย: เครื่องแพง ผลิตช้าไม่ต่อเนื่อง"
        ]
      },
      {
        page: 28, pageEnd: 33,
        title: "กระบวนการผลิตแก้ว (5 ขั้นตอน)",
        hot: true,
        points: [
          "1. วัตถุดิบ: ทรายแก้ว (SiO₂) + โซดาแอช (Na₂CO₃) + หินปูน (CaCO₃)",
          "2. Melting/Fining (1500–1600°C): หลอมเป็นเนื้อเดียวไร้ฟอง",
          "3. Shaping (700–1000°C): ขึ้นรูป",
          "4. Quenching: เย็นตัวเร็วมาก → ไม่ตกผลึก ได้ Amorphous ใสไม่มีขอบเกรน",
          "5. Annealing: อบลดความเค้นตกค้าง → แข็งแรงขึ้น ทน Thermal shock ดีขึ้น"
        ],
        hook: "Quenching ทำให้ใส (ไม่ตกผลึก) | Annealing ทำให้แข็งแรง (ลดความเค้น)"
      },
      {
        page: 34, pageEnd: 41,
        title: "เทคนิคขึ้นรูปแก้ว",
        points: [
          "Blow & Blow = ขวดปากแคบ | Press & Blow = ขวดปากกว้าง",
          "Drawing (ท่อผ่านแมนเดรล), Fiber making, Float Glass (กระจกแผ่นลอยบนดีบุกหลอม)"
        ]
      },
      {
        page: 42, pageEnd: 48,
        title: "Glass vs Glass-Ceramic & ความโปร่งใส",
        hot: true,
        points: [
          "Single crystal (Sapphire) & Amorphous (Glass) → ไม่มีรอยต่อ/รูพรุน → ใส",
          "Polycrystalline มีขอบเกรน/รูพรุน → แสงกระเจิง → ทึบแสง",
          "Glass-Ceramic: อบให้ตกผลึกขนาดเล็กมาก (ไม่ทึบแสง) เพื่อเพิ่มความแข็งแรงและทนความร้อน"
        ]
      },
      {
        page: 49, pageEnd: 57,
        title: "การผลิตปูนซีเมนต์ปอร์ตแลนด์ (Hydraulic Cement)",
        hot: true,
        points: [
          "แข็งตัวด้วยปฏิกิริยา Hydration (ทำปฏิกิริยากับน้ำ)",
          "ผสมหินปูน + ดินเหนียว/หินดินดาน → เผาเตาหมุน 1450°C (Calcination) → ได้ปูนเม็ด (Clinker: C₂S, C₃S, C₃A, C₄AF)",
          "เย็นตัวฉับพลัน → บดละเอียดผสมกับยิปซัม (ตัวหน่วงปฏิกิริยาไฮเดรชัน)"
        ],
        hook: "เติมยิปซัมตอนบด Clinker เพื่อหน่วงไม่ให้ปูนแข็งตัวเร็วเกินไป!"
      },
      {
        page: 58, pageEnd: 65,
        title: "ตารางสรุปเปรียบเทียบ 3 สายการผลิต",
        points: [
          "Polycrystalline: ผง → Forming → Sintering | Glass: วัตถุดิบ → Melting → Forming (+ Quench/Anneal) | Cement: วัตถุดิบ → Calcining & Milling → ผสมน้ำ & Forming"
        ]
      }
    ]
  },
  {
    id: "ch03",
    folder: "03",
    shortTitle: "ชม.6 · ElectroMat",
    title: "Optical, Electrical & Magnetic Properties",
    subtitle: "Band Gap, ตัวนำ/กึ่งตัวนำ/ไดอิเล็กตริก, Superconductor, แม่เหล็ก และแสง",
    timeBudget: "45 นาที + 10 นาทีทวนรวม (ชม.ที่ 6)",
    totalPages: 51,
    slides: [
      {
        page: 1, pageEnd: 4,
        title: "Electronic Band Structure (แถบพลังงาน)",
        hot: true,
        points: [
          "Valence band (ล่าง) vs Conduction band (บน) คั่นด้วย Band Gap (Eg = เขตห้ามมีอิเล็กตรอน)",
          "โลหะ: แถบซ้อนทับกัน (ไม่มี Eg) | เซรามิกและพอลิเมอร์: Eg > 2 eV (กว้าง)"
        ]
      },
      {
        page: 5, pageEnd: 9,
        title: "วัสดุไฟฟ้า 4 กลุ่ม & สูตรการนำไฟฟ้าโลหะ",
        formula: true,
        points: [
          "4 กลุ่ม: Superconductor, Conductor, Semiconductor, Insulator/Dielectric",
          "โลหะ: vd = μe·E, J = n·e·vd, σ = n·e·μe (ขึ้นกับจำนวนตัวพาประจุ n และสภาพเคลื่อนที่ μe)"
        ]
      },
      {
        page: 10, pageEnd: 11,
        title: "Semiconductors (Intrinsic vs Extrinsic)",
        hot: true,
        points: [
          "Intrinsic (สารบริสุทธิ์): อุณหภูมิสูงขึ้น → นำไฟฟ้ามากขึ้น! (e⁻ ข้าม Eg ได้มากขึ้น)",
          "Extrinsic (เติม Dopant): Donor → N-type (นำด้วย e⁻) | Acceptor → P-type (นำด้วย Hole)"
        ]
      },
      {
        page: 12, pageEnd: 17,
        title: "Dielectric: Linear vs Non-linear (Piezo/Pyro/Ferro)",
        hot: true,
        points: [
          "Linear: ผลึกสมมาตร เกิดขั้วเฉพาะเมื่อมีสนามไฟฟ้า",
          "Non-linear (ผลึกไม่สมมาตร): Piezoelectric (แรงกด ↔ ไฟฟ้า, หัวฉีดดีเซล/Quartz), Pyroelectric (อุณหภูมิ → ขั้วเปลี่ยน, IR sensor), Ferroelectric (มี Hysteresis loop, ค่าคงที่ไดอิเล็กตริก ~20,000 ทำตัวเก็บประจุ)"
        ]
      },
      {
        page: 18, pageEnd: 22,
        title: "Superconductor & Meissner Effect",
        hot: true,
        points: [
          "ความต้านทาน = 0 เมื่อ T < Tc และ H < Hc",
          "Completely Diamagnetic (-χm): เหนี่ยวนำกระแสที่ผิวสร้างสนามแม่เหล็กต้านออก ทำให้ภายในไม่มีสนามแม่เหล็ก → แม่เหล็กลอยได้ (Meissner Effect, รถไฟ MAGLEV)"
        ]
      },
      {
        page: 23, pageEnd: 25,
        title: "สมบัติแม่เหล็ก: Ferro vs Ferrimagnetism",
        hot: true,
        points: [
          "เกิดจาก Unpaired electron หมุนรอบตัวเอง (Spin)",
          "Ferromagnetism (โลหะ Fe, Ni, Co): ไดโพลทิศเดียวกัน | Ferrimagnetism (เซรามิก Ferrites เช่น Fe₃O₄): ทิศตรงข้ามแต่ขนาดไม่เท่ากัน",
          "เซรามิกทั่วไปไม่เป็นแม่เหล็ก ยกเว้น Ferrites | เกิน Curie Temp จะเสียสภาพแม่เหล็ก"
        ]
      },
      {
        page: 26, pageEnd: 31,
        title: "Domain & Hysteresis Loop (Hard vs Soft Magnet)",
        hot: true,
        points: [
          "Hard Magnet: วง Hysteresis กว้าง เสียความเป็นแม่เหล็กยาก → แม่เหล็กถาวร, เก็บข้อมูล",
          "Soft Magnet: วง Hysteresis แคบ เสียความเป็นแม่เหล็กง่าย → มอเตอร์, หม้อแปลง, แม่เหล็กไฟฟ้า",
          "ความชันกราฟ M-H คือสภาพยอม (χ)"
        ]
      },
      {
        page: 32, pageEnd: 34,
        title: "สมบัติเชิงแสง: โลหะ vs อโลหะ",
        hot: true,
        points: [
          "โลหะ: ทึบแสง สะท้อนแสงดี (มันเงา)",
          "อโลหะ (เซรามิก/พอลิเมอร์): Eg กว้างกว่าพลังงานแสง จึงไม่ดูดกลืนแสง → Single crystal & Amorphous โปร่งใส, แต่ Polycrystalline มีขอบเกรน/รูพรุนทำให้แสงกระเจิงจึงทึบแสง"
        ]
      },
      {
        page: 35, pageEnd: 39,
        title: "สี, การดูดกลืน และใยแก้วนำแสง",
        points: [
          "ดูดกลืนแสงเมื่อพลังงานคลื่น ≥ Eg | ผิวเรียบสะท้อนแสงดีกว่าผิวขรุขระ",
          "Total Internal Reflection (ใยแก้วนำแสง): แกนกลาง (Core) ต้องมีดัชนีหักเห n สูงกว่าชั้นเคลือบ (Clad)"
        ]
      },
      {
        page: 40, pageEnd: 51,
        title: "Luminescence, Photoelectric, LED, Laser & สรุป",
        points: [
          "Fluorescence/Luminescence: ดูด UV แล้วปล่อยแสงวิสิเบิล | Photoelectric: ดูดแสงแล้วนำไฟฟ้า",
          "LED: Electroluminescence (จ่ายไฟแล้วเปล่งแสง) | Laser: แสงอาพันธ์ (Coherent light)",
          "สรุป: ไฟฟ้า → ตัวพาประจุ | แม่เหล็ก → Unpaired electron | แสง → Band structure + โครงสร้างจุลภาค"
        ]
      }
    ]
  },
  {
    id: "ch05",
    folder: "05",
    shortTitle: "ทวน · Metals & Alloys",
    title: "Metals and Alloys (โลหะและโลหะผสม)",
    subtitle: "เหล็กกล้า (AISI/SAE, Stainless), เหล็กหล่อ 4 ชนิด และโลหะนอกกลุ่มเหล็ก (Al, Cu, Mg, Ti, Ni)",
    timeBudget: "ทบทวนเพิ่มเติม",
    totalPages: 47,
    slides: [
      {
        page: 1, pageEnd: 3,
        title: "ภาพรวมบท Metals and Alloys",
        points: [
          "สมดุล 3 ด้านของโลหะ: Strength (ความแข็งแรง) – Formability (ขึ้นรูปได้) – Processability (แปรรูปได้)",
          "เป้าหมาย: Classify (จำแนก) → Explain (อธิบายโครงสร้าง) → Compare (เทียบ) → Select (เลือกใช้งาน)"
        ]
      },
      {
        page: 4,
        title: "Ferrous vs Non-Ferrous Metals",
        hot: true, note: true,
        points: [
          "Ferrous (มีเหล็กเป็นหลัก): Steels (เหล็กกล้า) และ Cast Irons (เหล็กหล่อ)",
          "Non-Ferrous (ไม่ใช่เหล็ก/เหล็กผสมน้อย): Aluminum, Copper, Magnesium, Titanium, Nickel — เด่นเรื่องเบา นำไฟฟ้า หรือทนกัดกร่อน"
        ]
      },
      {
        page: 5,
        title: "ปริมาณคาร์บอนแยก Steels กับ Cast Irons",
        hot: true, note: true,
        points: [
          "Steels (เหล็กกล้า): ~0.02–2.1 wt% C",
          "Cast Irons (เหล็กหล่อ): ~2.1–4.3 wt% C (+ Silicon ช่วยเกิดแกรไฟต์)",
          "ยิ่ง C เพิ่ม → ความแข็งและความแข็งแรงเพิ่ม แต่ความเหนียวและความเชื่อมได้ลดลง"
        ],
        hook: "จำเส้นแบ่ง 2.1% C: น้อยกว่า = เหล็กกล้า | มากกว่า = เหล็กหล่อ"
      },
      {
        page: 6,
        title: "รหัสเหล็กกล้า AISI / SAE (เช่น 1045)",
        hot: true,
        points: [
          "2 ตัวหน้า (10xx) = ตระกูล Plain-carbon steel",
          "2 ตัวหลัง (45) = ปริมาณคาร์บอนโดยประมาณ 0.45 wt% C",
          "รหัสบอกเฉพาะส่วนผสมเคมี ยังไม่บอกสภาพการอบชุบ (โครงสร้าง Ferrite ขาว + Pearlite ดำ)"
        ]
      },
      {
        page: 7,
        title: "โน้ตปฏิกิริยาเฟส: Eutectic / Eutectoid / Peritectic",
        note: true,
        points: [
          "Eutectic: L ⇌ S₁ + S₂ (เช่น L ⇌ γ + Fe₃C)",
          "Eutectoid: S₁ ⇌ S₂ + S₃ (เช่น γ ⇌ α + Fe₃C [Cementite])",
          "Peritectic: L + S₁ ⇌ S₂ (เช่น L + δ ⇌ γ)"
        ]
      },
      {
        page: 8,
        title: "สมดุล Ferrite – Pearlite – Cementite",
        note: true,
        points: [
          "Low carbon (เหนียวสุด) → Medium carbon → High carbon (แข็งสุด ค่าความชันสูงสุด)",
          "Pearlite = ชั้นสลับของ Ferrite + Cementite; ยิ่ง C เพิ่ม สัดส่วน Pearlite ยิ่งเพิ่ม"
        ]
      },
      {
        page: 9,
        title: "Low-Carbon Steel (< 0.25 wt% C)",
        points: [
          "มี Ferrite เป็นหลัก → เหนียว ขึ้นรูปง่าย เชื่อมง่าย",
          "เพิ่มความแข็งแรงด้วย Cold working (เช่น ตัวถังรถ กระป๋อง ลวด เหล็กโครงสร้าง)"
        ]
      },
      {
        page: 10,
        title: "Medium-Carbon Steel (0.25–0.60 wt% C)",
        hot: true, note: true,
        points: [
          "สมดุลความแข็งแรงและความเหนียว (เช่น เพลา เฟือง ชิ้นส่วนรถไฟ)",
          "กระบวนการ: Heat (เป็น Austenite) → Quench (เย็นเร็วจัด ได้ Martensite แข็งแต่เปราะ) → Temper (ได้ Tempered Martensite)"
        ]
      },
      {
        page: 11,
        title: "High-Carbon Steel (0.60–1.0 wt% C)",
        note: true,
        points: [
          "โครงสร้าง Pearlite / Cementite มาก → แข็งมาก ทนสึกหรอดี แต่เปราะ (Ductility ต่ำ)",
          "ใช้งาน: สปริง ลวดรับแรงสูง มีดตัด (Cutting tools)"
        ]
      },
      {
        page: 12, pageEnd: 13,
        title: "ตัวอย่างรหัส AISI-SAE & โค้ดสีโรงงาน",
        points: [
          "1020 (แผ่น/ทั่วไป), 1045 (เพลา/เฟือง), 1080 (สปริง/ลวด); เกรดเดียวกันสมบัติเปลี่ยนได้ตาม Heat treatment",
          "สีที่แต้มปลายแท่งเหล็กเป็นรหัสเฉพาะของแต่ละร้าน ไม่ใช่มาตรฐานสากล (ต้องเช็ก Certificate)"
        ]
      },
      {
        page: 14, pageEnd: 15,
        title: "ข้อจำกัด Plain-Carbon Steel & ธาตุผสม (Alloying Elements)",
        note: true,
        points: [
          "เหล็กคาร์บอนธรรมดาชุบแข็งทะลุชิ้นหนาไม่ได้ ทนกัดกร่อน/อุณหภูมิต่ำไม่ดี → ต้องเติมธาตุผสม:",
          "Cr (ป้องกันกัดกร่อน/ทนสึก), Ni (เพิ่มความเหนียว/เสถียร Austenite), Mo (เพิ่มความแข็ง/ทนร้อน), V (ทำให้เกรนละเอียด)"
        ]
      },
      {
        page: 16,
        title: "Stainless Steel: ฟิล์ม Cr₂O₃ ซ่อมตัวเองได้",
        hot: true, note: true,
        points: [
          "ต้องมีโครเมียมอย่างน้อย ~10.5 wt% Cr เพื่อสร้างฟิล์ม Passive (Cr₂O₃) บางๆ ป้องกันสนิม",
          "ฟิล์มซ่อมตัวเองได้เมื่อมี O₂ แต่แพ้คลอไรด์ (Cl⁻) หรือซอกอับ O₂"
        ]
      },
      {
        page: 17, pageEnd: 18,
        title: "Stainless Steel 3 ตระกูล (Ferritic / Martensitic / Austenitic)",
        hot: true, note: true,
        points: [
          "Ferritic (BCC): Cr สูง, แม่เหล็กดูดติด, ชุบแข็งไม่ได้ → ท่อไอเสีย เครื่องใช้ไฟฟ้า",
          "Martensitic: Cr + C สูง, ชุบแข็งได้, แข็งมาก → มีดผ่าตัด เพลา",
          "Austenitic (FCC): Cr + Ni (Ni ทำให้ออสเทไนต์เสถียรที่อุณหภูมิห้อง), ไม่ดูดแม่เหล็ก, ทนกัดกร่อน/ขึ้นรูปดีสุด → ถังเคมี ท่อ"
        ],
        hook: "จำตระกูลแม่เหล็กไม่ดูด: Austenitic (เติม Ni, FCC) | ทำมีด: Martensitic"
      },
      {
        page: 19, pageEnd: 21,
        title: "Cast Iron (เหล็กหล่อ 2–4% C, 1–3% Si) & รูปแบบแกรไฟต์",
        hot: true, note: true,
        points: [
          "C สูงช่วยลดจุดหลอมเหลว, Si ช่วยให้เกิดแกรไฟต์ (หล่อง่าย)",
          "รูปร่างคาร์บอนเป็นตัวกำหนดสมบัติ: Flakes (Gray), Nodules (Ductile), Cementite (White), Temper carbon (Malleable)"
        ]
      },
      {
        page: 22,
        title: "1. Gray Cast Iron (เหล็กหล่อเทา - Flakes)",
        hot: true, note: true,
        points: [
          "แกรไฟต์เป็นเกล็ด (Flakes) → รับแรงดึงไม่ดี (เปราะ) แต่ซับแรงสั่นสะเทือนดีเยี่ยม และกลึงง่าย",
          "ใช้งาน: ฐานเครื่องจักร เสื้อสูบ"
        ]
      },
      {
        page: 23,
        title: "2. Ductile / Nodular Cast Iron (เหล็กหล่อเหนียว - Nodules)",
        points: [
          "เติม Mg/Ce ให้แกรไฟต์เป็นก้อนกลม → ลดจุดรวมความเค้น แข็งแรงและเหนียวขึ้นมาก",
          "ใช้งาน: เพลาข้อเหวี่ยง เฟือง ท่อรับแรงดัน"
        ]
      },
      {
        page: 24,
        title: "3. White Cast Iron (เหล็กหล่อขาว - Cementite)",
        note: true,
        points: [
          "Si ต่ำ + เย็นตัวเร็ว → คาร์บอนอยู่ในรูป Fe₃C (Cementite) → แข็งมากๆ ทนเสียดสี แต่เปราะมาก",
          "ใช้งาน: ลูกบอลบดแร่ แผ่นกันสึก (งานเสียดสีที่ไม่มีแรงกระแทก)"
        ]
      },
      {
        page: 25,
        title: "4. Malleable Cast Iron (เหล็กหล่ออบเหนียว)",
        note: true,
        points: [
          "เอา White iron มาอบอ่อนนานๆ (~700°C 30+ ชม.) ให้ Cementite สลายเป็น Temper carbon",
          "ความเหนียวและความกลึงง่ายดีขึ้นมาก (ใช้ทำข้อต่อท่อ)"
        ]
      },
      {
        page: 26, pageEnd: 27,
        title: "ผลของ Matrix & ตารางสรุปเหล็กหล่อ 4 ชนิด",
        hot: true,
        points: [
          "Ferritic matrix (เหนียว/กลึงง่าย) vs Pearlitic matrix (แข็งแรง/ทนสึก)",
          "สรุป: Gray (Flakes/ซับสั่น/ฐานเครื่อง), Ductile (Nodules/เหนียว/ข้อเหวี่ยง), White (Cementite/แข็งทนสึก), Malleable (Temper C/ข้อต่อท่อ)"
        ]
      },
      {
        page: 28, pageEnd: 29,
        title: "Non-Ferrous: Aluminum (2.70 g/cm³)",
        note: true,
        points: [
          "หนักประมาณ 1/3 ของเหล็ก, นำไฟฟ้า/ความร้อนสูง, มีฟิล์มออกไซด์กันสนิม, รีไซเคิลคุ้มค่า",
          "ใช้งาน: โครงสร้างเครื่องบิน ฮีตซิงก์ สายไฟ กระป๋อง"
        ]
      },
      {
        page: 30, pageEnd: 32,
        title: "Wrought vs Cast Al & รหัส 4 หลัก + Temper",
        hot: true, note: true,
        points: [
          "Wrought (รีด/อัดรีด/ทุบขึ้นรูป) vs Cast (หล่อ)",
          "รหัส 4 หลัก: 1xxx (บริสุทธิ์), 2xxx (Al-Cu), 3xxx (Al-Mn), 4xxx (Al-Si), 5xxx (Al-Mg), 6xxx (Al-Mg-Si), 7xxx (Al-Zn)",
          "Temper: F (ตามผลิต), O (อบอ่อน), H (Strain hardened/ขึ้นรูปเย็น), T (อบชุบความร้อน เช่น T6 = Solution treat → Quench → Artificially age)"
        ]
      },
      {
        page: 33, pageEnd: 35,
        title: "Al แบบอบชุบไม่ได้ (1,3,5) vs อบชุบได้ (2,6,7 - Precipitation Hardening)",
        hot: true,
        points: [
          "1xxx, 3xxx (กระป๋อง), 5xxx (งานเรือ): เพิ่มความแข็งด้วย Solid solution + Cold work (รหัส H)",
          "2xxx (เครื่องบิน), 6xxx (Extrusion), 7xxx (โครงเครื่องบินแกร่งสูง): อบชุบ Precipitation Hardening (เกิดตะกอนละเอียดขวาง Dislocation; ถ้า Overaging ตะกอนโตความแข็งแรงจะลด)"
        ]
      },
      {
        page: 36, pageEnd: 37,
        title: "Cast Al (เติม Si) & กรณีศึกษาการเลือก Al",
        note: true,
        points: [
          "เติม Silicon (Si) ใน Al หล่อเพื่อลดจุดหลอมและเพิ่มความไหลตัว (Fluidity) ช่วยให้หล่อชิ้นงานบางซับซ้อนได้",
          "ตัวอย่างเลือกใช้: กระป๋อง (3xxx-H), อะลูมิเนียมเส้น (6061-T6), โครงเครื่องบิน (7xxx-T6), เสื้อเกียร์หล่อ (Al-Si)"
        ]
      },
      {
        page: 38, pageEnd: 41,
        title: "Copper (FCC): ทองเหลือง (Brass) vs สัมฤทธิ์ (Bronze)",
        hot: true, note: true,
        points: [
          "Cu เป็น FCC → เหนียวสูง ขึ้นรูปง่าย นำไฟฟ้า/ความร้อนดีเยี่ยม",
          "ทองแดง + สังกะสี (Zn) = ทองเหลือง (Brass): Zn ต่ำ (α-brass, FCC) ดัดเย็นดี | Zn สูง (α+β) แข็งแรงขึ้น ดัดร้อนดี",
          "ทองแดง + Sn / Al / Si = สัมฤทธิ์ (Bronze): Tin bronze (แบริ่ง), Al bronze (ใบพัดเรือทนน้ำทะเล), Si bronze (น็อตทนกัดกร่อน)"
        ]
      },
      {
        page: 42,
        title: "Beryllium Copper",
        points: [
          "เติม Be เล็กน้อยทำให้ทำ Precipitation Hardening ได้ → ได้ทั้งความแข็งแรงสูงและนำไฟฟ้าดี",
          "ใช้งาน: สปริงหน้าสัมผัสไฟฟ้า เครื่องมือไม่เกิดประกายไฟ (Non-sparking)"
        ]
      },
      {
        page: 43,
        title: "Magnesium (1.74 g/cm³)",
        note: true,
        points: [
          "โลหะโครงสร้างที่เบาที่สุด หล่อฉีด (Die-casting) ดีมาก (โครงเบาะ กล่องอิเล็กทรอนิกส์)",
          "ข้อควรระวัง: น้ำโลหะไวไฟ/ออกซิไดซ์ง่าย ต้องควบคุมบรรยากาศขณะหลอม"
        ]
      },
      {
        page: 44,
        title: "Titanium (4.5 g/cm³)",
        hot: true, note: true,
        points: [
          "แข็งแรงจำเพาะสูงมาก ทนกัดกร่อนเยี่ยม (ฟิล์มออกไซด์เสถียร) เข้ากับร่างกายได้ดี → กระดูกเทียม ใบพัดเทอร์ไบน์",
          "อุณหภูมิห้องเป็น α (HCP) → สูงกว่า 882°C เปลี่ยนเป็น β (BCC); ข้อจำกัด: ราคาแพง"
        ]
      },
      {
        page: 45, pageEnd: 47,
        title: "Nickel Alloys & สรุปการเลือกใช้โลหะ (Case Study)",
        hot: true, note: true,
        points: [
          "Ni-Cu (Monel): งานทะเล/เคมี | Ni-base Superalloy: ทนความร้อนและออกซิเดชันสูงมาก → ใบพัดเทอร์ไบน์",
          "จับคู่ใช้งาน (Slide 46): ซับแรงสั่น (Gray cast iron), Extrusion เบา (6xxx Al), สปริงนำไฟฟ้า (Beryllium Cu), งานทะเล+เบา (Ti alloy), ใบพัดร้อนจัด (Ni superalloy)"
        ]
      }
    ]
  },
  {
    id: "lab06",
    folder: "lab06",
    shortTitle: "Lab 6 · Rolling Motion",
    title: "PHY 191 Lab 6: Rolling Motion",
    subtitle: "ความเร่งของวัตถุกลิ้งลงพื้นเอียง, ค่า n ตามรูปร่าง, กราฟ t² vs s และการรายงาน Error",
    timeBudget: "PHY 191 · 10 สไลด์",
    totalPages: 10,
    slides: [
      {
        page: 1, pageEnd: 2,
        title: "วัตถุประสงค์ Lab 6: Rolling Motion",
        points: [
          "ศึกษาความเร่งของวัตถุที่กลิ้งลงตามพื้นเอียง (Acceleration of a rolling body downhill)"
        ]
      },
      {
        page: 3, pageEnd: 4,
        title: "สูตรความเร่งบนพื้นเอียง & ค่า n ตามรูปร่างวัตถุ",
        hot: true, formula: true,
        points: [
          "ไถลไร้แรงเสียดทาน (n = 0): a = g sin θ",
          "กลิ้งลงพื้นเอียง: a = (g sin θ) / (1 + n)",
          "จำค่า n: ทรงกลมตัน (Solid sphere) = 2/5 | ทรงกระบอกตัน (Solid cylinder) = 1/2 | ทรงกระบอกกลวงบาง (Thin hollow cylinder) = 1"
        ],
        hook: "ยิ่ง n น้อย ยิ่งกลิ้งเร็ว: ไถล (0) > ทรงกลมตัน (2/5) > ทรงกระบอกตัน (1/2) > ทรงกระบอกกลวง (1)"
      },
      {
        page: 5, pageEnd: 6,
        title: "สมการการเคลื่อนที่ & การพล็อตกราฟหา a",
        hot: true, formula: true,
        points: [
          "ปล่อยจากหยุดนิ่ง (u = 0): s = ½ a t² → จัดรูปเชิงเส้น: t² = (2/a) s",
          "พล็อตกราฟ: แกน Y = t² (s²), แกน X = s (m)",
          "Slope = 2/a → ดังนั้น a = 2 / Slope"
        ],
        hook: "กราฟ Lab 6: แกน Y = t², แกน X = s → a = 2 / Slope"
      },
      {
        page: 7, pageEnd: 10,
        title: "การคำนวณค่าคลาดเคลื่อน (Error) & การรายงานผล",
        hot: true, formula: true,
        points: [
          "ค่าเฉลี่ย ± (Max - Min)/2, แปลงเป็น % error ก่อนนำไปยกกำลัง: %Error(t²) = 2 × %Error(t)",
          "ความชัน: Slope = Best slope ± (Max slope - Min slope)/2",
          "a = 2 / Slope (ใช้ %Error เดียวกับ Slope) และปัดค่า Error ให้มีเลขนัยสำคัญ 1 ตัว (1 sig fig) เสมอ!"
        ],
        hook: "Error มีเลขนัยสำคัญ 1 ตัว (เช่น ± 0.05) และทศนิยมของค่าหลักต้องตรงกับ Error (เช่น 0.39 ± 0.05 m/s²)"
      }
    ]
  },
  {
    id: "lab07",
    folder: "lab07",
    shortTitle: "Lab 7 · SHM (Spring)",
    title: "PHY 191 Lab 7: Simple Harmonic Motion",
    subtitle: "การเคลื่อนที่แบบฮาร์มอนิกอย่างง่าย, ค่าคงที่สปริง k, มวลสปริง ms และกราฟ T² vs m",
    timeBudget: "PHY 191 · 12 สไลด์",
    totalPages: 12,
    slides: [
      {
        page: 1, pageEnd: 2,
        title: "วัตถุประสงค์ Lab 7: Simple Harmonic Motion",
        points: [
          "วิเคราะห์การสั่นแบบ SHM ของระบบมวลติดสปริง เพื่อหาค่าคงที่สปริง (k) และมวลของสปริง (ms)"
        ]
      },
      {
        page: 3, pageEnd: 5,
        title: "กฎของฮุก (Hooke's Law) & คาบการสั่นที่มีมวลสปริง",
        hot: true, formula: true,
        points: [
          "แรงดึงกลับ: Fs = -kx = m(d²x/dt²) → ω = √(k/m)",
          "คาบอุดมคติ: T = 2π √(m/k)",
          "เมื่อคิดมวลสปริง (ms): T = 2π √((m + ms/3) / k) (ใช้ 1/3 ของมวลสปริง!)"
        ],
        hook: "มวลสปริงคิดแค่ 1 ใน 3: m_eff = m + ms/3"
      },
      {
        page: 6,
        title: "การพล็อตกราฟ T² vs m เพื่อหา k และ ms",
        hot: true, formula: true,
        points: [
          "สมการเชิงเส้น: T² = (4π²/k) m + (4π² ms)/(3k)",
          "แกน Y = T² (s²), แกน X = m (kg)",
          "Slope = 4π²/k → k = 4π² / Slope",
          "จุดตัดแกน Y (c) = (4π² ms)/(3k) → ms = (3 k c) / (4π²)"
        ],
        hook: "Slope หา k (4π²/Slope) | จุดตัดแกน Y หา ms (3kc/4π²)"
      },
      {
        page: 7, pageEnd: 12,
        title: "การคำนวณ Error ของ k และ ms (1 Sig Fig)",
        hot: true, formula: true,
        points: [
          "%Error(T²) = 2 × %Error(T) (เช่น 2 × 3.57% = 7.14%)",
          "%Error(k) = %Error(Slope) เพราะ 4π² เป็นค่าคงที่",
          "%Error(ms) = %Error(k) + %Error(c) (คูณ/หารเอา %Error มาบวกกัน!) และปัด Error เป็น 1 sig fig"
        ],
        hook: "ms = 3kc/4π² มีทั้ง k และ c คูณกัน → เอา %Error(k) + %Error(c) มาบวกกัน"
      }
    ]
  },
  {
    id: "lab08",
    folder: "lab08",
    shortTitle: "Lab 8 · Resonance Tube",
    title: "PHY 191 Lab 8: Resonance Tube",
    subtitle: "การสั่นพ้องในท่อปลายปิด 1 ด้าน, End Correction (e) และอัตราเร็วเสียงในอากาศ (v)",
    timeBudget: "PHY 191 · 11 สไลด์",
    totalPages: 11,
    slides: [
      {
        page: 1, pageEnd: 2,
        title: "วัตถุประสงค์ Lab 8: Resonance Tube",
        points: [
          "ศึกษาการสั่นพ้องของคลื่นเสียงในท่อปลายปิด 1 ด้าน และหาอัตราเร็วเสียงในอากาศ (v)"
        ]
      },
      {
        page: 3, pageEnd: 4,
        title: "ทฤษฎีท่อปลายปิด 1 ด้าน & End Correction (e)",
        hot: true, formula: true,
        points: [
          "ท่อปลายเปิด 1 ด้าน ปิด 1 ด้าน: λ = 4L / n สำหรับ n = 1, 3, 5, ... (เลขคี่เท่านั้น!)",
          "โหมดแรก (n = 1): Antinode เกิดเลยปากท่อออกไปเล็กน้อยระยะ e → L₁ + e = λ/4",
          "จาก v = fλ จะได้ L₁ + e = v / (4f)"
        ],
        hook: "ท่อปลายปิด 1 ด้านมีเฉพาะฮาร์มอนิกเลขคี่ (1, 3, 5,...) และ Antinode เลยปากท่อไประยะ e"
      },
      {
        page: 5,
        title: "การพล็อตกราฟ L₁ vs 1/f เพื่อหา v และ e",
        hot: true, formula: true,
        points: [
          "สมการเชิงเส้น: L₁ = (v/4)(1/f) - e",
          "แกน Y = L₁ (m), แกน X = 1/f (s)",
          "Slope = v/4 → v = 4 × Slope",
          "จุดตัดแกน Y (c) = -e → e = -c (ค่า c จะติดลบ ทำให้ e เป็นบวก)"
        ],
        hook: "v = 4 × Slope | e = -c (อย่าลืมเครื่องหมายลบ!)"
      },
      {
        page: 6, pageEnd: 11,
        title: "การคำนวณ v, e และ Error (1 Sig Fig)",
        hot: true,
        points: [
          "%Error(v) = %Error(Slope) (4 เป็นค่าคงที่)",
          "ตัวอย่าง: v = 338.84 ± 35.04 → ปัด Error เป็น 1 sig fig → รายงาน v = 340 ± 40 m/s",
          "ตัวอย่าง: e = 1.6 ± 1.4 → รายงาน e = 2 ± 1 cm"
        ]
      }
    ]
  },
  {
    id: "lab09",
    folder: "lab09",
    shortTitle: "Lab 9 · Ideal Gas",
    title: "PHY 191 Lab 9: Ideal Gas (Isothermal Process)",
    subtitle: "กฎของบอยล์, PV = nRT, ปริมาตรคงค้าง V₀ และกราฟ 1/P vs V",
    timeBudget: "PHY 191 · 8 สไลด์",
    totalPages: 8,
    slides: [
      {
        page: 1, pageEnd: 3,
        title: "วัตถุประสงค์ & กฎแก๊สอุดมคติ",
        hot: true, formula: true,
        points: [
          "Boyle's Law (T คงที่): P ลดลงเมื่อ V เพิ่มขึ้น",
          "Charles & Gay-Lussac (P คงที่): V เพิ่มขึ้นเมื่อ T เพิ่มขึ้น",
          "PV = nRT (R = 8.31 J/mol·K, T ต้องเป็นหน่วย Kelvin!)"
        ],
        hook: "Isothermal = อุณหภูมิ T คงที่ (กฎของบอยล์) และต้องเปลี่ยน °C เป็น Kelvin (+ 273)"
      },
      {
        page: 4,
        title: "สมการเชิงเส้นเมื่อมีปริมาตร V₀ & การพล็อตกราฟ",
        hot: true, formula: true,
        points: [
          "มีอากาศส่วนหนึ่งอยู่ในท่อต่อและกล่อง (V₀ คงที่): P(V + V₀) = nRT",
          "จัดรูป: 1/P = (1/(nRT)) V + V₀/(nRT)",
          "แกน Y = 1/P (Pa⁻¹), แกน X = V (m³)",
          "Slope = 1 / (nRT) → n = 1 / (Slope × R × T)"
        ],
        hook: "ระวังแกน! Y = 1/P, X = V → n = 1 / (Slope × R × T)"
      },
      {
        page: 5, pageEnd: 8,
        title: "ตัวอย่างคำนวณจำนวนโมล (n) & การรายงานผล",
        hot: true,
        points: [
          "T = 25.0°C = 298 K, R = 8.31 J/mol·K",
          "%Error(n) = %Error(Slope) (เมื่อ R, T คงที่)",
          "ปัด Error เป็น 1 sig fig: 3.204 ± 0.229 × 10⁻³ → 3.2 ± 0.2 × 10⁻³ mol"
        ]
      }
    ]
  },
  {
    id: "lab10",
    folder: "lab10",
    shortTitle: "Lab 10 · Cooling Law",
    title: "PHY 191 Lab 10: Newton's Law of Cooling",
    subtitle: "กฎการเย็นตัวของนิวตัน, กราฟ ln(T - Ta) vs t และการหาค่า k",
    timeBudget: "PHY 191 · 7 สไลด์",
    totalPages: 7,
    slides: [
      {
        page: 1, pageEnd: 3,
        title: "ทฤษฎีกฎการเย็นตัวของนิวตัน",
        hot: true, formula: true,
        points: [
          "อัตราการเย็นตัวแปรผันตรงกับผลต่างอุณหภูมิระหว่างวัตถุ (T) กับสิ่งแวดล้อม (Ta): dQ/dt ∝ (T - Ta) เมื่อผลต่างไม่มาก",
          "T = Ta + (T₀ - Ta)e⁻ᵏᵗ",
          "รูปเชิงเส้น: ln(T - Ta) = -kt + ln(T₀ - Ta) (k = cooling coefficient)"
        ]
      },
      {
        page: 4,
        title: "การพล็อตกราฟ ln(T - Ta) vs t เพื่อหาค่า k",
        hot: true, formula: true,
        points: [
          "แกน Y = ln(T - Ta), แกน X = t (min)",
          "Slope = -k (ความชันติดลบ!) → k = -Slope",
          "จุดตัดแกน Y (c) = ln(T₀ - Ta)"
        ],
        hook: "กราฟเอียงลง Slope ติดลบ → k = -Slope (หน่วย min⁻¹)"
      },
      {
        page: 5, pageEnd: 7,
        title: "การคำนวณ Error ของ (T - Ta) และ ln(T - Ta)",
        hot: true, formula: true,
        points: [
          "ผลต่างอุณหภูมิ: Δ(T - Ta) = ΔT + ΔTa (บวก/ลบ เอา Absolute error มาบวกกัน!)",
          "Error ของลอการิทึม: Δln(T - Ta) = [ln(Max) - ln(Min)] / 2",
          "ปัด Error ของ k ให้มี 1 sig fig: 0.0413 ± 0.0048 → 0.041 ± 0.005 min⁻¹"
        ],
        hook: "Error ของ T-Ta ให้เอา ΔT+ΔTa มาบวกกัน แล้วหา Error ของ ln จาก [ln(Max)-ln(Min)]/2"
      }
    ]
  }
];
